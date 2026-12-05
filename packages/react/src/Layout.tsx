import type { HTMLAttributes, ReactNode } from "react";

export interface LayoutProps extends HTMLAttributes<HTMLDivElement> {
  children: ReactNode;
}

export function Container({ children, className = "", ...props }: LayoutProps) {
  return <div {...props} className={["udi-container", className].filter(Boolean).join(" ")}>{children}</div>;
}

export function Stack({ children, className = "", ...props }: LayoutProps) {
  return <div {...props} className={["udi-stack", className].filter(Boolean).join(" ")}>{children}</div>;
}

export function Cluster({ children, className = "", ...props }: LayoutProps) {
  return <div {...props} className={["udi-cluster", className].filter(Boolean).join(" ")}>{children}</div>;
}
