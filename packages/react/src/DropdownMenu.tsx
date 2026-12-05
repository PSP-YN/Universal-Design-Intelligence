import { useEffect, useId, useRef, useState } from "react";
import type { ButtonHTMLAttributes, HTMLAttributes } from "react";

export interface DropdownMenuItem {
  id: string;
  label: string;
  disabled?: boolean;
  onSelect: () => void;
}

export interface DropdownMenuProps {
  label: string;
  items: DropdownMenuItem[];
  triggerProps?: Omit<ButtonHTMLAttributes<HTMLButtonElement>, "onClick" | "aria-haspopup" | "aria-expanded">;
  menuProps?: Omit<HTMLAttributes<HTMLDivElement>, "children" | "role">;
}

export function DropdownMenu({ label, items, triggerProps, menuProps }: DropdownMenuProps) {
  const [open, setOpen] = useState(false);
  const generatedId = useId();
  const menuId = `udi-menu-${generatedId}`;
  const rootRef = useRef<HTMLDivElement>(null);
  const triggerRef = useRef<HTMLButtonElement>(null);
  const menuRef = useRef<HTMLDivElement>(null);

  const enabledItems = () => Array.from(menuRef.current?.querySelectorAll<HTMLButtonElement>('[role="menuitem"]:not(:disabled)') ?? []);
  const focusItem = (position: "first" | "last") => {
    const candidates = enabledItems();
    (position === "first" ? candidates[0] : candidates[candidates.length - 1])?.focus();
  };

  useEffect(() => {
    if (!open) return;
    focusItem("first");
    const onPointerDown = (event: PointerEvent) => {
      if (!rootRef.current?.contains(event.target as Node)) setOpen(false);
    };
    const onFocusIn = (event: FocusEvent) => {
      if (!rootRef.current?.contains(event.target as Node)) setOpen(false);
    };
    document.addEventListener("pointerdown", onPointerDown);
    document.addEventListener("focusin", onFocusIn);
    return () => {
      document.removeEventListener("pointerdown", onPointerDown);
      document.removeEventListener("focusin", onFocusIn);
    };
  }, [open]);

  const onMenuKeyDown = (event: React.KeyboardEvent<HTMLDivElement>) => {
    const candidates = enabledItems();
    const currentIndex = candidates.indexOf(document.activeElement as HTMLButtonElement);
    if (event.key === "ArrowDown" || event.key === "ArrowUp") {
      event.preventDefault();
      const delta = event.key === "ArrowDown" ? 1 : -1;
      candidates[(currentIndex + delta + candidates.length) % candidates.length]?.focus();
    } else if (event.key === "Home") {
      event.preventDefault();
      focusItem("first");
    } else if (event.key === "End") {
      event.preventDefault();
      focusItem("last");
    } else if (event.key === "Escape" || event.key === "Tab") {
      setOpen(false);
      if (event.key === "Escape") {
        event.preventDefault();
        triggerRef.current?.focus();
      }
    }
  };

  return (
    <div ref={rootRef} className="udi-dropdown">
      <button
        {...triggerProps}
        ref={triggerRef}
        type="button"
        className={["udi-dropdown__trigger", triggerProps?.className].filter(Boolean).join(" ")}
        aria-haspopup="menu"
        aria-expanded={open}
        aria-controls={menuId}
        onClick={() => setOpen((value) => !value)}
        onKeyDown={(event) => {
          triggerProps?.onKeyDown?.(event);
          if (event.defaultPrevented) return;
          if (event.key === "ArrowDown" || event.key === "Enter" || event.key === " ") {
            event.preventDefault();
            setOpen(true);
          }
        }}
      >
        {label}
        <span aria-hidden="true" className="udi-dropdown__chevron">▾</span>
      </button>
      {open ? (
        <div {...menuProps} ref={menuRef} id={menuId} role="menu" aria-label={`${label} options`} className={["udi-dropdown__menu", menuProps?.className].filter(Boolean).join(" ")} onKeyDown={onMenuKeyDown}>
          {items.map((item) => (
            <button
              key={item.id}
              type="button"
              role="menuitem"
              className="udi-dropdown__item"
              disabled={item.disabled}
              onClick={() => {
                item.onSelect();
                setOpen(false);
                triggerRef.current?.focus();
              }}
            >
              {item.label}
            </button>
          ))}
        </div>
      ) : null}
    </div>
  );
}
