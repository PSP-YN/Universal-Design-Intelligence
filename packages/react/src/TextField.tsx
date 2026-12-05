import { useId } from "react";
import type { InputHTMLAttributes } from "react";

export interface TextFieldProps extends InputHTMLAttributes<HTMLInputElement> {
  label: string;
  hint?: string;
  error?: string;
}

export function TextField({
  id,
  label,
  hint,
  error,
  className = "",
  disabled = false,
  "aria-describedby": describedBy,
  "aria-invalid": ariaInvalid,
  ...inputProps
}: TextFieldProps) {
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
