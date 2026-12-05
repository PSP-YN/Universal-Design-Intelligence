import { useId, useMemo, useRef, useState } from "react";
import type { InputHTMLAttributes, KeyboardEvent } from "react";

export interface ComboboxOption {
  value: string;
  label: string;
  description?: string;
  disabled?: boolean;
}

export interface ComboboxFieldProps extends Omit<InputHTMLAttributes<HTMLInputElement>, "value" | "defaultValue" | "onChange"> {
  label: string;
  options: ComboboxOption[];
  value?: string;
  defaultValue?: string;
  onChange?: (value: string) => void;
  hint?: string;
  error?: string;
  emptyMessage?: string;
  loading?: boolean;
}

/** Searchable single-select field. Uses the ARIA combobox/listbox pattern. */
export function ComboboxField({
  id, label, options, value, defaultValue = "", onChange, hint, error,
  emptyMessage = "No matching options.", loading = false, disabled = false,
  className = "", placeholder = "Search options…", onBlur, onFocus,
  ...inputProps
}: ComboboxFieldProps) {
  const generatedId = useId();
  const inputId = id ?? generatedId;
  const listboxId = `${inputId}-listbox`;
  const hintId = hint ? `${inputId}-hint` : undefined;
  const errorId = error ? `${inputId}-error` : undefined;
  const descriptionIds = [inputProps["aria-describedby"], hintId, errorId].filter(Boolean).join(" ") || undefined;
  const [internalValue, setInternalValue] = useState(defaultValue);
  const selectedValue = value ?? internalValue;
  const selected = options.find((option) => option.value === selectedValue);
  const [query, setQuery] = useState("");
  const [open, setOpen] = useState(false);
  const [activeIndex, setActiveIndex] = useState(-1);
  const inputRef = useRef<HTMLInputElement>(null);
  const visibleOptions = useMemo(() => {
    const needle = query.trim().toLocaleLowerCase();
    return options.filter((option) => !needle || `${option.label} ${option.description ?? ""}`.toLocaleLowerCase().includes(needle));
  }, [options, query]);
  const activeOption = activeIndex >= 0 ? visibleOptions[activeIndex] : undefined;
  const activeId = activeOption ? `${listboxId}-option-${options.indexOf(activeOption)}` : undefined;

  function commit(option: ComboboxOption) {
    if (option.disabled) return;
    if (value === undefined) setInternalValue(option.value);
    onChange?.(option.value);
    setQuery("");
    setOpen(false);
    setActiveIndex(-1);
  }

  function moveActive(direction: 1 | -1) {
    const enabled = visibleOptions.map((option, index) => ({ option, index })).filter(({ option }) => !option.disabled);
    if (!enabled.length) return;
    const current = enabled.findIndex(({ index }) => index === activeIndex);
    const next = current < 0 ? (direction === 1 ? 0 : enabled.length - 1) : (current + direction + enabled.length) % enabled.length;
    setActiveIndex(enabled[next]?.index ?? -1);
  }

  function handleKeyDown(event: KeyboardEvent<HTMLInputElement>) {
    if (event.key === "ArrowDown") { event.preventDefault(); if (!open) setOpen(true); moveActive(1); }
    else if (event.key === "ArrowUp") { event.preventDefault(); if (!open) setOpen(true); moveActive(-1); }
    else if (event.key === "Home" && open) { event.preventDefault(); const index = visibleOptions.findIndex((option) => !option.disabled); setActiveIndex(index); }
    else if (event.key === "End" && open) { event.preventDefault(); let index = -1; for (let i = visibleOptions.length - 1; i >= 0; i -= 1) { const candidate = visibleOptions[i]; if (candidate && !candidate.disabled) { index = i; break; } } setActiveIndex(index); }
    else if (event.key === "Enter" && open && activeOption) { event.preventDefault(); commit(activeOption); }
    else if (event.key === "Escape" && open) { event.preventDefault(); setOpen(false); setActiveIndex(-1); setQuery(""); }
  }

  return <div className="udi-field udi-combobox">
    <label className="udi-label" htmlFor={inputId}>{label}</label>
    <div className="udi-combobox__control">
      <input
        {...inputProps}
        ref={inputRef}
        id={inputId}
        role="combobox"
        aria-autocomplete="list"
        aria-haspopup="listbox"
        aria-expanded={open}
        aria-controls={listboxId}
        aria-activedescendant={open ? activeId : undefined}
        aria-describedby={descriptionIds}
        aria-invalid={error ? true : inputProps["aria-invalid"]}
        autoComplete="off"
        disabled={disabled}
        value={open ? query : selected?.label ?? ""}
        placeholder={placeholder}
        className={["udi-input", "udi-combobox__input", className].filter(Boolean).join(" ")}
        onFocus={(event) => { setOpen(true); setQuery(""); setActiveIndex(-1); onFocus?.(event); }}
        onBlur={(event) => { setOpen(false); setQuery(""); setActiveIndex(-1); onBlur?.(event); }}
        onChange={(event) => { setQuery(event.target.value); setOpen(true); setActiveIndex(-1); if (value === undefined) setInternalValue(""); onChange?.(""); }}
        onKeyDown={handleKeyDown}
      />
      <span className="udi-combobox__chevron" aria-hidden="true">⌄</span>
    </div>
    {open ? <ul className="udi-combobox__listbox" id={listboxId} role="listbox" aria-label={`${label} options`}>
      {loading ? <li className="udi-combobox__message" role="status">Loading options…</li> : visibleOptions.length ? visibleOptions.map((option) => {
        const index = options.indexOf(option);
        return <li key={option.value} id={`${listboxId}-option-${index}`} role="option" aria-selected={option.value === selectedValue} aria-disabled={option.disabled || undefined} data-active={index === activeIndex} className="udi-combobox__option" onMouseDown={(event) => event.preventDefault()} onMouseEnter={() => !option.disabled && setActiveIndex(index)} onClick={() => commit(option)}>
          <span className="udi-combobox__option-copy"><strong>{option.label}</strong>{option.description ? <small>{option.description}</small> : null}</span>
          {option.value === selectedValue ? <span aria-hidden="true">✓</span> : null}
        </li>;
      }) : <li className="udi-combobox__message">{emptyMessage}</li>}
    </ul> : null}
    {hint ? <p className="udi-help" id={hintId}>{hint}</p> : null}
    {error ? <p className="udi-error" id={errorId} aria-live="polite" aria-atomic="true">{error}</p> : null}
  </div>;
}
