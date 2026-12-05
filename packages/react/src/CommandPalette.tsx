"use client";

import { useEffect, useId, useMemo, useRef, useState } from "react";

export interface CommandPaletteItem {
  id: string;
  label: string;
  onSelect: () => void;
  description?: string;
  keywords?: string[];
  group?: string;
  disabled?: boolean;
}

export interface CommandPaletteProps {
  open: boolean;
  onOpenChange: (open: boolean) => void;
  commands: CommandPaletteItem[];
  label?: string;
  placeholder?: string;
  emptyMessage?: string;
  enableGlobalShortcut?: boolean;
}

function scoreCommand(command: CommandPaletteItem, query: string): number {
  const normalized = query.trim().toLocaleLowerCase();
  if (!normalized) return 0;
  const terms = normalized.split(/\s+/).filter(Boolean);
  const searchable = [command.label, command.description ?? "", ...(command.keywords ?? [])]
    .join(" ")
    .toLocaleLowerCase();
  if (terms.every((term) => searchable.includes(term))) {
    const label = command.label.toLocaleLowerCase();
    if (label === normalized) return 0;
    if (label.startsWith(normalized)) return 1;
    if (label.split(/\s+/).some((word) => word.startsWith(normalized))) return 2;
    return 3;
  }
  return Number.POSITIVE_INFINITY;
}

export function CommandPalette({
  open,
  onOpenChange,
  commands,
  label = "Command menu",
  placeholder = "Search commands…",
  emptyMessage = "No matching commands.",
  enableGlobalShortcut = true,
}: CommandPaletteProps) {
  const [query, setQuery] = useState("");
  const [activeIndex, setActiveIndex] = useState(0);
  const dialogRef = useRef<HTMLDialogElement>(null);
  const inputRef = useRef<HTMLInputElement>(null);
  const optionRefs = useRef<Array<HTMLDivElement | null>>([]);
  const generatedId = useId();
  const listboxId = `udi-command-list-${generatedId}`;

  const filtered = useMemo(() => commands
    .map((command, index) => ({ command, index, score: scoreCommand(command, query) }))
    .filter((item) => Number.isFinite(item.score))
    .sort((a, b) => a.score - b.score || a.index - b.index)
    .map(({ command }) => command), [commands, query]);

  const activeCommand = filtered[activeIndex];
  const activeOptionId = activeCommand ? `udi-command-${generatedId}-${activeIndex}` : undefined;

  useEffect(() => {
    const dialog = dialogRef.current;
    if (!dialog) return;
    if (open && !dialog.open) {
      setQuery("");
      setActiveIndex(0);
      dialog.showModal();
      requestAnimationFrame(() => inputRef.current?.focus());
    } else if (!open && dialog.open) {
      dialog.close();
    }
  }, [open]);

  useEffect(() => {
    if (!enableGlobalShortcut) return;
    const onGlobalKeyDown = (event: KeyboardEvent) => {
      if ((event.metaKey || event.ctrlKey) && event.key.toLocaleLowerCase() === "k" && !event.altKey) {
        event.preventDefault();
        onOpenChange(true);
      }
    };
    window.addEventListener("keydown", onGlobalKeyDown);
    return () => window.removeEventListener("keydown", onGlobalKeyDown);
  }, [enableGlobalShortcut, onOpenChange]);

  useEffect(() => {
    setActiveIndex((current) => Math.min(current, Math.max(0, filtered.length - 1)));
    optionRefs.current[activeIndex]?.scrollIntoView?.({ block: "nearest" });
  }, [filtered.length, activeIndex]);

  const selectActive = () => {
    if (!activeCommand || activeCommand.disabled) return;
    activeCommand.onSelect();
    onOpenChange(false);
  };

  const onInputKeyDown = (event: React.KeyboardEvent<HTMLInputElement>) => {
    if (event.key === "ArrowDown") {
      event.preventDefault();
      setActiveIndex((current) => filtered.length ? (current + 1) % filtered.length : 0);
    } else if (event.key === "ArrowUp") {
      event.preventDefault();
      setActiveIndex((current) => filtered.length ? (current - 1 + filtered.length) % filtered.length : 0);
    } else if (event.key === "Home" && filtered.length) {
      event.preventDefault();
      setActiveIndex(0);
    } else if (event.key === "End" && filtered.length) {
      event.preventDefault();
      setActiveIndex(filtered.length - 1);
    } else if (event.key === "Enter") {
      event.preventDefault();
      selectActive();
    }
  };

  const groups = new Map<string, Array<{ command: CommandPaletteItem; index: number }>>();
  filtered.forEach((command, index) => {
    const group = command.group ?? "Commands";
    const items = groups.get(group) ?? [];
    items.push({ command, index });
    groups.set(group, items);
  });

  return (
    <dialog
      ref={dialogRef}
      className="udi-command-palette"
      aria-label={label}
      onClose={() => onOpenChange(false)}
      onCancel={(event) => {
        event.preventDefault();
        onOpenChange(false);
      }}
      onClick={(event) => {
        if (event.target === event.currentTarget) onOpenChange(false);
      }}
    >
      <div className="udi-command-palette__surface">
        <label className="udi-visually-hidden" htmlFor={`udi-command-search-${generatedId}`}>{label}</label>
        <input
          ref={inputRef}
          id={`udi-command-search-${generatedId}`}
          className="udi-command-palette__search"
          type="search"
          role="combobox"
          aria-autocomplete="list"
          aria-expanded={open}
          aria-controls={listboxId}
          aria-activedescendant={activeOptionId}
          placeholder={placeholder}
          value={query}
          onChange={(event) => {
            setQuery(event.target.value);
            setActiveIndex(0);
          }}
          onKeyDown={onInputKeyDown}
        />
        <div className="udi-command-palette__results" id={listboxId} role="listbox" aria-label={label}>
          {filtered.length === 0 ? (
            <p className="udi-command-palette__empty" role="status">{emptyMessage}</p>
          ) : Array.from(groups.entries()).map(([group, items]) => (
            <div className="udi-command-palette__group" key={group} role="group" aria-label={group}>
              <h3 className="udi-command-palette__group-label">{group}</h3>
              {items.map(({ command, index }) => (
                <div
                  ref={(element) => { optionRefs.current[index] = element; }}
                  id={`udi-command-${generatedId}-${index}`}
                  key={command.id}
                  role="option"
                  aria-selected={index === activeIndex}
                  aria-disabled={command.disabled || undefined}
                  className="udi-command-palette__option"
                  data-active={index === activeIndex ? "true" : undefined}
                  onMouseMove={() => setActiveIndex(index)}
                  onClick={() => {
                    if (command.disabled) return;
                    command.onSelect();
                    onOpenChange(false);
                  }}
                >
                  <span className="udi-command-palette__option-copy">
                    <span className="udi-command-palette__option-label">{command.label}</span>
                    {command.description ? <span className="udi-command-palette__option-description">{command.description}</span> : null}
                  </span>
                  {command.disabled ? <span className="udi-command-palette__hint">Unavailable</span> : null}
                </div>
              ))}
            </div>
          ))}
        </div>
        <div className="udi-command-palette__footer">
          <span><kbd>↑</kbd><kbd>↓</kbd> Navigate</span>
          <span><kbd>↵</kbd> Select</span>
          <span><kbd>Esc</kbd> Close</span>
        </div>
      </div>
    </dialog>
  );
}
