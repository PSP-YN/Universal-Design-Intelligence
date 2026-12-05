import { useId } from "react";
import type { TextareaHTMLAttributes } from "react";
export interface TextareaFieldProps extends TextareaHTMLAttributes<HTMLTextAreaElement> { label: string; hint?: string; error?: string; }
export function TextareaField({ id, label, hint, error, className = "", "aria-describedby": describedBy, "aria-invalid": ariaInvalid, ...props }: TextareaFieldProps) {
  const generatedId = useId(); const fieldId = id ?? generatedId;
  const hintId = hint ? `${fieldId}-hint` : undefined; const errorId = error ? `${fieldId}-error` : undefined;
  const descriptionIds = [describedBy, hintId, errorId].filter(Boolean).join(" ") || undefined;
  return <div className="udi-field"><label className="udi-label" htmlFor={fieldId}>{label}</label><textarea {...props} id={fieldId} className={["udi-textarea", className].filter(Boolean).join(" ")} aria-describedby={descriptionIds} aria-invalid={error ? true : ariaInvalid} />{hint ? <p className="udi-help" id={hintId}>{hint}</p> : null}{error ? <p className="udi-error" id={errorId} aria-live="polite" aria-atomic="true">{error}</p> : null}</div>;
}
