import Link from "next/link";
import type { AnchorHTMLAttributes, ButtonHTMLAttributes, ReactNode } from "react";

type CommonProps = { variant?: "primary" | "secondary" | "tertiary"; children: ReactNode; className?: string };
type LinkButtonProps = CommonProps & AnchorHTMLAttributes<HTMLAnchorElement> & { href: string };
type NativeButtonProps = CommonProps & ButtonHTMLAttributes<HTMLButtonElement> & { href?: never };

export function Button(props: LinkButtonProps | NativeButtonProps) {
  const { variant = "primary", children, className = "", ...rest } = props;
  const classes = ["udi-button", `udi-button--${variant}`, className].filter(Boolean).join(" ");
  if ("href" in props && props.href) {
    const { href, ...linkProps } = rest as Omit<LinkButtonProps, keyof CommonProps>;
    return <Link href={href} className={classes} {...linkProps}>{children}</Link>;
  }
  return <button className={classes} type="button" {...(rest as ButtonHTMLAttributes<HTMLButtonElement>)}>{children}</button>;
}
