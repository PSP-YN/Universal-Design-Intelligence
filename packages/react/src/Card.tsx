import type { HTMLAttributes, ReactNode } from "react";

export interface CardProps extends HTMLAttributes<HTMLDivElement> {
  children: ReactNode;
}

export function Card({ children, className = "", ...props }: CardProps) {
  return <div {...props} className={["udi-card", className].filter(Boolean).join(" ")}>{children}</div>;
}
