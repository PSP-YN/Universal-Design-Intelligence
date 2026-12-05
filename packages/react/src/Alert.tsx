import type { HTMLAttributes, ReactNode } from "react";
export type AlertVariant = "info" | "success" | "warning" | "danger";
export interface AlertProps extends HTMLAttributes<HTMLDivElement> {
  variant?: AlertVariant;
  title?: string;
  children: ReactNode;
}
export function Alert({ variant = "info", title, children, className = "", role, ...props }: AlertProps) {
  const liveRole = role ?? (variant === "danger" ? "alert" : "status");
  return <div {...props} className={["udi-alert", `udi-alert--${variant}`, className].filter(Boolean).join(" ")} role={liveRole}>
    {title ? <p className="udi-alert__title">{title}</p> : null}
    <div className="udi-alert__content">{children}</div>
  </div>;
}
