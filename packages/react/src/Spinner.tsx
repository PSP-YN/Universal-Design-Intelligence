import type { HTMLAttributes } from "react";
export interface SpinnerProps extends HTMLAttributes<HTMLSpanElement> { label?: string; size?: "sm" | "md" | "lg"; }
export function Spinner({ label = "Loading", size = "md", className = "", ...props }: SpinnerProps) {
  return <span {...props} className={["udi-spinner", `udi-spinner--${size}`, className].filter(Boolean).join(" ")} role="status">
    <span className="udi-spinner__visual" aria-hidden="true" />
    <span className="udi-visually-hidden">{label}</span>
  </span>;
}
