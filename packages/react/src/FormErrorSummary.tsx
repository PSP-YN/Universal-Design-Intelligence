import { useEffect, useId, useRef } from "react";

export interface FormFieldError {
  /** The id of the invalid form control. */
  fieldId: string;
  /** A human-readable field name, such as "Email address". */
  label: string;
  /** A concise explanation of how to correct the value. */
  message: string;
}

export interface FormErrorSummaryProps {
  errors: FormFieldError[];
  title?: string;
  focusOnMount?: boolean;
  className?: string;
}

/**
 * A form-level error summary. Render it after validation fails and before the
 * form controls. Each link moves focus to its corresponding invalid control.
 */
export function FormErrorSummary({
  errors,
  title = "There is a problem",
  focusOnMount = false,
  className = "",
}: FormErrorSummaryProps) {
  const headingRef = useRef<HTMLHeadingElement>(null);
  const generatedId = useId();
  const headingId = "udi-form-error-summary-" + generatedId.replace(/:/g, "");

  useEffect(() => {
    if (focusOnMount && errors.length > 0) headingRef.current?.focus();
  }, [focusOnMount, errors.length]);

  if (errors.length === 0) return null;

  return (
    <section
      className={["udi-form-error-summary", className].filter(Boolean).join(" ")}
      role="alert"
      aria-labelledby={headingId}
    >
      <h2
        id={headingId}
        ref={headingRef}
        tabIndex={-1}
        className="udi-form-error-summary__title"
      >
        {title}
      </h2>
      <p>Please review the following fields:</p>
      <ul>
        {errors.map((error) => (
          <li key={error.fieldId}>
            <a
              href={`#${encodeURIComponent(error.fieldId)}`}
              onClick={(event) => {
                event.preventDefault();
                const field = document.getElementById(error.fieldId);
                field?.focus();
                field?.scrollIntoView({ behavior: "smooth", block: "center" });
              }}
            >
              {error.label}: {error.message}
            </a>
          </li>
        ))}
      </ul>
    </section>
  );
}
