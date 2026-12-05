import { useId } from "react";
import type { SelectHTMLAttributes } from "react";
export interface SelectOption { value: string; label: string; disabled?: boolean; }
export interface SelectFieldProps extends SelectHTMLAttributes<HTMLSelectElement> { label: string; options: SelectOption[]; placeholder?: string; hint?: string; error?: string; }
export function SelectField({ id, label, options, placeholder, hint, error, className = "", "aria-describedby": describedBy, "aria-invalid": ariaInvalid, ...props }: SelectFieldProps) {
  const generatedId = useId(); const selectId = id ?? generatedId;
  const hintId = hint ? `${selectId}-hint` : undefined; const errorId = error ? `${selectId}-error` : undefined;
  const descriptionIds = [describedBy, hintId, errorId].filter(Boolean).join(" ") || undefined;
  return <div className="udi-field"><label className="udi-label" htmlFor={selectId}>{label}</label><select {...props} id={selectId} className={["udi-select", className].filter(Boolean).join(" ")} aria-describedby={descriptionIds} aria-invalid={error ? true : ariaInvalid}>
    {placeholder ? <option value="" disabled>{placeholder}</option> : null}
    {options.map((option) => <option key={option.value} value={option.value} disabled={option.disabled}>{option.label}</option>)}
  </select>{hint ? <p className="udi-help" id={hintId}>{hint}</p> : null}{error ? <p className="udi-error" id={errorId} aria-live="polite" aria-atomic="true">{error}</p> : null}</div>;
}
