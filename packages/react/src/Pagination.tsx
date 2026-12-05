import type { ButtonHTMLAttributes, HTMLAttributes } from "react";

export interface PaginationProps extends Omit<HTMLAttributes<HTMLElement>, "onChange"> {
  currentPage: number;
  totalPages: number;
  onPageChange: (page: number) => void;
  siblingCount?: number;
  label?: string;
  previousLabel?: string;
  nextLabel?: string;
  buttonProps?: Omit<ButtonHTMLAttributes<HTMLButtonElement>, "onClick" | "type">;
}

export function Pagination({
  currentPage,
  totalPages,
  onPageChange,
  siblingCount = 2,
  label = "Pagination",
  previousLabel = "Previous",
  nextLabel = "Next",
  className = "",
  buttonProps,
  ...props
}: PaginationProps) {
  const pageCount = Math.max(0, Math.floor(totalPages));
  if (pageCount <= 1) return null;

  const page = Math.min(pageCount, Math.max(1, Math.floor(currentPage)));
  const siblings = Math.max(0, Math.floor(siblingCount));
  const start = Math.max(1, page - siblings);
  const end = Math.min(pageCount, page + siblings);
  const pages = Array.from({ length: end - start + 1 }, (_, index) => start + index);

  const renderButton = (text: string, target: number, disabled: boolean, ariaLabel?: string, current = false) => (
    <button
      {...buttonProps}
      type="button"
      className={["udi-pagination__button", buttonProps?.className].filter(Boolean).join(" ")}
      disabled={disabled}
      aria-label={ariaLabel}
      aria-current={current ? "page" : undefined}
      onClick={() => onPageChange(target)}
    >
      {text}
    </button>
  );

  return (
    <nav {...props} aria-label={label} className={["udi-pagination", className].filter(Boolean).join(" ")}>
      <ul className="udi-pagination__list">
        <li>{renderButton(previousLabel, page - 1, page === 1, previousLabel)}</li>
        {start > 1 ? (
          <>
            <li>{renderButton("1", 1, false, "Page 1")}</li>
            {start > 2 ? <li aria-hidden="true" className="udi-pagination__ellipsis">…</li> : null}
          </>
        ) : null}
        {pages.map((number) => (
          <li key={number}>
            {renderButton(String(number), number, false, `Page ${number}`, number === page)}
          </li>
        ))}
        {end < pageCount ? (
          <>
            {end < pageCount - 1 ? <li aria-hidden="true" className="udi-pagination__ellipsis">…</li> : null}
            <li>{renderButton(String(pageCount), pageCount, false, `Page ${pageCount}`)}</li>
          </>
        ) : null}
        <li>{renderButton(nextLabel, page + 1, page === pageCount, nextLabel)}</li>
      </ul>
    </nav>
  );
}
