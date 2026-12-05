import { useCallback, useMemo, useRef, useState } from "react";
import type { ChangeEvent, FormEvent } from "react";

export type FormErrors<T> = Partial<Record<keyof T, string>>;
export type FormTouched<T> = Partial<Record<keyof T, boolean>>;

export interface FormHelpers<T> {
  setFieldValue: <K extends keyof T>(name: K, value: T[K]) => void;
  setFieldError: <K extends keyof T>(name: K, message: string | undefined) => void;
  setErrors: (errors: FormErrors<T>) => void;
  setStatus: (message: string | null) => void;
  resetForm: () => void;
}

export interface UseFormOptions<T extends object> {
  initialValues: T;
  validate?: (values: T) => FormErrors<T> | Promise<FormErrors<T>>;
  validateField?: (name: keyof T, value: T[keyof T], values: T) => string | undefined | Promise<string | undefined>;
  validateOnChange?: boolean;
  validateOnBlur?: boolean;
  onSubmit: (values: T, helpers: FormHelpers<T>) => void | Promise<void>;
}

export interface FormFieldProps {
  name: string;
  value: string | number | readonly string[];
  onChange: (event: ChangeEvent<HTMLInputElement | HTMLTextAreaElement | HTMLSelectElement>) => void;
  onBlur: () => void;
}

export interface FormCheckboxFieldProps {
  name: string;
  checked: boolean;
  onChange: (event: ChangeEvent<HTMLInputElement>) => void;
  onBlur: () => void;
}

/**
 * Dependency-free form state and validation. Async field validation is guarded
 * against stale results; concurrent submits are ignored until the active submit
 * settles. The application remains responsible for schema choice and transport.
 */
export function useForm<T extends object>(options: UseFormOptions<T>) {
  const [values, setValues] = useState<T>(() => ({ ...options.initialValues }));
  const [errors, setErrorsState] = useState<FormErrors<T>>({});
  const [touched, setTouched] = useState<FormTouched<T>>({});
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [status, setStatus] = useState<string | null>(null);
  const validationVersions = useRef(new Map<keyof T, number>());
  const submitLock = useRef(false);
  const initialValues = useRef({ ...options.initialValues });

  const setFieldError = useCallback(<K extends keyof T>(name: K, message: string | undefined) => {
    setErrorsState((current) => {
      const next = { ...current };
      if (message) next[name] = message;
      else delete next[name];
      return next;
    });
  }, []);

  const setErrors = useCallback((next: FormErrors<T>) => setErrorsState(next), []);

  const setFieldValue = useCallback(<K extends keyof T>(name: K, value: T[K]) => {
    setValues((current) => ({ ...current, [name]: value }));
    setStatus(null);
    validationVersions.current.set(name, (validationVersions.current.get(name) ?? 0) + 1);
    if (!options.validateOnChange) setFieldError(name, undefined);
  }, [options.validateOnChange, setFieldError]);

  const validateOne = useCallback(async (name: keyof T, currentValues: T) => {
    if (!options.validateField) return;
    const version = (validationVersions.current.get(name) ?? 0) + 1;
    validationVersions.current.set(name, version);
    try {
      const message = await options.validateField(name, currentValues[name], currentValues);
      if (validationVersions.current.get(name) === version) setFieldError(name, message);
    } catch {
      if (validationVersions.current.get(name) === version) {
        setFieldError(name, "Could not validate this field. Try again.");
      }
    }
  }, [options.validateField, setFieldError]);

  const handleChange = useCallback((name: keyof T, value: T[keyof T]) => {
    setFieldValue(name, value as T[keyof T]);
    if (options.validateOnChange && options.validateField) {
      const nextValues = { ...values, [name]: value } as T;
      void validateOne(name, nextValues);
    }
  }, [options.validateOnChange, options.validateField, setFieldValue, validateOne, values]);

  const handleBlur = useCallback((name: keyof T) => {
    setTouched((current) => ({ ...current, [name]: true }));
    if (options.validateOnBlur) void validateOne(name, values);
  }, [options.validateOnBlur, validateOne, values]);

  const getFieldProps = useCallback((name: keyof T): FormFieldProps => ({
    name: String(name),
    value: (typeof values[name] === "string" || typeof values[name] === "number" || Array.isArray(values[name])
      ? values[name]
      : String(values[name] ?? "")) as string | number | readonly string[],
    onChange: (event) => handleChange(name, event.currentTarget.value as T[keyof T]),
    onBlur: () => handleBlur(name),
  }), [values, handleChange, handleBlur]);

  const getCheckboxFieldProps = useCallback((name: keyof T): FormCheckboxFieldProps => ({
    name: String(name),
    checked: Boolean(values[name]),
    onChange: (event) => handleChange(name, event.currentTarget.checked as T[keyof T]),
    onBlur: () => handleBlur(name),
  }), [values, handleChange, handleBlur]);

  const resetForm = useCallback(() => {
    for (const name of Object.keys(initialValues.current) as (keyof T)[]) {
      validationVersions.current.set(name, (validationVersions.current.get(name) ?? 0) + 1);
    }
    setValues({ ...initialValues.current });
    setErrorsState({});
    setTouched({});
    setStatus(null);
  }, []);

  const helpers = useMemo<FormHelpers<T>>(() => ({
    setFieldValue,
    setFieldError,
    setErrors,
    setStatus,
    resetForm,
  }), [setFieldValue, setFieldError, setErrors, setStatus, resetForm]);

  const handleSubmit = useCallback(async (event?: FormEvent<HTMLFormElement>) => {
    event?.preventDefault();
    if (submitLock.current) return;
    submitLock.current = true;
    setIsSubmitting(true);
    setStatus(null);
    setTouched(Object.fromEntries(Object.keys(values).map((key) => [key, true])) as FormTouched<T>);
    for (const name of Object.keys(values) as (keyof T)[]) {
      validationVersions.current.set(name, (validationVersions.current.get(name) ?? 0) + 1);
    }
    try {
      const validationErrors = options.validate ? await options.validate(values) : {};
      setErrorsState(validationErrors);
      if (Object.values(validationErrors).some(Boolean)) return;
      await options.onSubmit(values, helpers);
    } catch (error) {
      setStatus(error instanceof Error ? error.message : "Something went wrong. Please try again.");
    } finally {
      submitLock.current = false;
      setIsSubmitting(false);
    }
  }, [values, options.validate, options.onSubmit, helpers]);

  return {
    values,
    errors,
    touched,
    isSubmitting,
    status,
    setStatus,
    setErrors,
    setFieldError,
    setFieldValue,
    handleChange,
    handleBlur,
    getFieldProps,
    getCheckboxFieldProps,
    handleSubmit,
    resetForm,
  };
}
