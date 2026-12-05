"use client";
import { useId } from "react";
import type { InputHTMLAttributes } from "react";

export type DateTimeInputType = "date" | "time" | "datetime-local" | "month" | "week";

export interface DateTimeFieldProps extends Omit<InputHTMLAttributes<HTMLInputElement>, "type"> {
  label: string;
  type?: DateTimeInputType;
  hint?: string;
  error?: string;
}

/**
 * Accessible wrapper for native date/time inputs. The browser owns the picker UI;
 * consumers own timezone conversion, validation and persistence.
 */
export function DateTimeField({
  id,
  label,
  type = "date",
  hint,
  error,
  className = "",
  disabled = false,
  "aria-describedby": describedBy,
  "aria-invalid": ariaInvalid,
  ...inputProps
}: DateTimeFieldProps) {
  const generatedId = useId();
  const inputId = id ?? generatedId;
  const hintId = hint ? `${inputId}-hint` : undefined;
  const errorId = error ? `${inputId}-error` : undefined;
  const descriptionIds = [describedBy, hintId, errorId].filter(Boolean).join(" ") || undefined;

  return (
    <div className="udi-field">
      <label className="udi-label" htmlFor={inputId}>{label}</label>
      <input
        {...inputProps}
        id={inputId}
        type={type}
        className={["udi-input", className].filter(Boolean).join(" ")}
        disabled={disabled}
        aria-describedby={descriptionIds}
        aria-invalid={error ? true : ariaInvalid}
      />
      {hint ? <p className="udi-help" id={hintId}>{hint}</p> : null}
      {error ? <p className="udi-error" id={errorId} aria-live="polite" aria-atomic="true">{error}</p> : null}
    </div>
  );
}
