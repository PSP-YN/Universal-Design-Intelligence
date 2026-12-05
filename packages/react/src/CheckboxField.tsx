import { useId } from "react";
import type { InputHTMLAttributes, ReactNode } from "react";
export interface CheckboxFieldProps extends Omit<InputHTMLAttributes<HTMLInputElement>, "type"> { label: ReactNode; hint?: string; error?: string; }
export function CheckboxField({ id, label, hint, error, className = "", "aria-describedby": describedBy, "aria-invalid": ariaInvalid, ...props }: CheckboxFieldProps) {
  const generatedId = useId(); const fieldId = id ?? generatedId;
  const hintId = hint ? `${fieldId}-hint` : undefined; const errorId = error ? `${fieldId}-error` : undefined;
  const descriptionIds = [describedBy, hintId, errorId].filter(Boolean).join(" ") || undefined;
  return <div className="udi-field"><div className="udi-checkbox-row"><input {...props} id={fieldId} className={["udi-checkbox", className].filter(Boolean).join(" ")} type="checkbox" aria-describedby={descriptionIds} aria-invalid={error ? true : ariaInvalid} /><label className="udi-label" htmlFor={fieldId}>{label}</label></div>{hint ? <p className="udi-help" id={hintId}>{hint}</p> : null}{error ? <p className="udi-error" id={errorId} aria-live="polite" aria-atomic="true">{error}</p> : null}</div>;
}
