import type { HTMLAttributes } from "react";

export interface BreadcrumbItem {
  label: string;
  href?: string;
  current?: boolean;
}

export interface BreadcrumbsProps extends Omit<HTMLAttributes<HTMLElement>, "children"> {
  items: BreadcrumbItem[];
  label?: string;
  separator?: string;
}

export function Breadcrumbs({
  items,
  label = "Breadcrumb",
  separator = "/",
  className = "",
  ...props
}: BreadcrumbsProps) {
  if (items.length === 0) return null;
  let currentIndex = items.length - 1;
  for (let index = items.length - 1; index >= 0; index -= 1) {
    if (items[index]?.current) {
      currentIndex = index;
      break;
    }
  }

  return (
    <nav {...props} aria-label={label} className={["udi-breadcrumbs", className].filter(Boolean).join(" ")}>
      <ol className="udi-breadcrumbs__list">
        {items.map((item, index) => {
          const current = index === currentIndex;
          return (
            <li className="udi-breadcrumbs__item" key={`${item.href ?? item.label}-${index}`}>
              {current ? (
                <span aria-current="page">{item.label}</span>
              ) : item.href ? (
                <a href={item.href}>{item.label}</a>
              ) : (
                <span>{item.label}</span>
              )}
              {index < items.length - 1 ? (
                <span aria-hidden="true" className="udi-breadcrumbs__separator">{separator}</span>
              ) : null}
            </li>
          );
        })}
      </ol>
    </nav>
  );
}
