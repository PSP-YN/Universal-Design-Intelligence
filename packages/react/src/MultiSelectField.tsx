import { useId, useMemo, useState } from "react";
import type { InputHTMLAttributes, KeyboardEvent } from "react";

export interface MultiSelectOption {
  value: string;
  label: string;
  description?: string;
  disabled?: boolean;
}

export interface MultiSelectFieldProps extends Omit<InputHTMLAttributes<HTMLInputElement>, "value" | "defaultValue" | "onChange"> {
  label: string;
  options: MultiSelectOption[];
  value?: string[];
  defaultValue?: string[];
  onChange?: (value: string[]) => void;
  hint?: string;
  error?: string;
  emptyMessage?: string;
  maxSelected?: number;
}

/** Searchable multi-select with removable tokens and an ARIA multi-select listbox. */
export function MultiSelectField({
  id, label, options, value, defaultValue = [], onChange, hint, error,
  emptyMessage = "No matching options.", maxSelected, disabled = false,
  className = "", placeholder = "Search and select…", onBlur, onFocus,
  ...inputProps
}: MultiSelectFieldProps) {
  const generatedId = useId();
  const inputId = id ?? generatedId;
  const listboxId = `${inputId}-listbox`;
  const hintId = hint ? `${inputId}-hint` : undefined;
  const errorId = error ? `${inputId}-error` : undefined;
  const descriptionIds = [inputProps["aria-describedby"], hintId, errorId].filter(Boolean).join(" ") || undefined;
  const [internalValue, setInternalValue] = useState<string[]>(defaultValue);
  const selectedValues = value ?? internalValue;
  const selectedSet = new Set(selectedValues);
  const [query, setQuery] = useState("");
  const [open, setOpen] = useState(false);
  const [activeIndex, setActiveIndex] = useState(-1);
  const visibleOptions = useMemo(() => {
    const needle = query.trim().toLocaleLowerCase();
    return options.filter((option) => !needle || `${option.label} ${option.description ?? ""}`.toLocaleLowerCase().includes(needle));
  }, [options, query]);
  const activeOption = activeIndex >= 0 ? visibleOptions[activeIndex] : undefined;
  const activeId = activeOption ? `${listboxId}-option-${options.indexOf(activeOption)}` : undefined;
  const canAdd = maxSelected === undefined || selectedValues.length < maxSelected;

  function commit(next: string[]) {
    if (value === undefined) setInternalValue(next);
    onChange?.(next);
  }
  function toggle(option: MultiSelectOption) {
    if (option.disabled || disabled) return;
    if (selectedSet.has(option.value)) commit(selectedValues.filter((item) => item !== option.value));
    else if (canAdd) commit([...selectedValues, option.value]);
    setQuery("");
    setActiveIndex(-1);
  }
  function moveActive(direction: 1 | -1) {
    const enabled = visibleOptions.map((option, index) => ({ option, index }))
      .filter(({ option }) => !option.disabled && (maxSelected === undefined || canAdd || selectedSet.has(option.value)));
    if (!enabled.length) return;
    const current = enabled.findIndex(({ index }) => index === activeIndex);
    const next = current < 0 ? (direction === 1 ? 0 : enabled.length - 1) : (current + direction + enabled.length) % enabled.length;
    setActiveIndex(enabled[next]?.index ?? -1);
  }
  function handleKeyDown(event: KeyboardEvent<HTMLInputElement>) {
    if (event.key === "ArrowDown") { event.preventDefault(); setOpen(true); moveActive(1); }
    else if (event.key === "ArrowUp") { event.preventDefault(); setOpen(true); moveActive(-1); }
    else if (event.key === "Home" && open) { event.preventDefault(); setActiveIndex(visibleOptions.findIndex((option) => !option.disabled && (maxSelected === undefined || canAdd || selectedSet.has(option.value)))); }
    else if (event.key === "End" && open) { event.preventDefault(); let index = -1; for (let i = visibleOptions.length - 1; i >= 0; i -= 1) { const candidate = visibleOptions[i]; if (candidate && !candidate.disabled && (maxSelected === undefined || canAdd || selectedSet.has(candidate.value))) { index = i; break; } } setActiveIndex(index); }
    else if (event.key === "Enter" && open && activeOption) { event.preventDefault(); toggle(activeOption); }
    else if (event.key === "Escape" && open) { event.preventDefault(); setOpen(false); setActiveIndex(-1); setQuery(""); }
    else if (event.key === "Backspace" && !query && selectedValues.length && !disabled) { commit(selectedValues.slice(0, -1)); }
  }

  return <div className="udi-field udi-multiselect">
    <label className="udi-label" htmlFor={inputId}>{label}</label>
    <div className="udi-multiselect__control">
      {selectedValues.map((selectedValue) => {
        const option = options.find((item) => item.value === selectedValue);
        if (!option) return null;
        return <span className="udi-multiselect__chip" key={selectedValue}>
          {option.label}
          <button type="button" className="udi-multiselect__remove" aria-label={`Remove ${option.label}`} disabled={disabled} onClick={() => commit(selectedValues.filter((item) => item !== selectedValue))}>×</button>
        </span>;
      })}
      <input
        {...inputProps}
        id={inputId}
        role="combobox"
        aria-label={label}
        aria-autocomplete="list"
        aria-haspopup="listbox"
        aria-expanded={open}
        aria-controls={listboxId}
        aria-activedescendant={open ? activeId : undefined}
        aria-describedby={descriptionIds}
        aria-invalid={error ? true : inputProps["aria-invalid"]}
        aria-disabled={disabled || undefined}
        autoComplete="off"
        disabled={disabled}
        value={query}
        placeholder={selectedValues.length ? "" : placeholder}
        className={["udi-input", "udi-multiselect__input", className].filter(Boolean).join(" ")}
        onFocus={(event) => { setOpen(true); onFocus?.(event); }}
        onBlur={(event) => { setOpen(false); setActiveIndex(-1); onBlur?.(event); }}
        onChange={(event) => { setQuery(event.target.value); setOpen(true); setActiveIndex(-1); }}
        onKeyDown={handleKeyDown}
      />
    </div>
    {open ? <ul className="udi-multiselect__listbox" id={listboxId} role="listbox" aria-label={`${label} options`} aria-multiselectable="true">
      {visibleOptions.length ? visibleOptions.map((option) => {
        const index = options.indexOf(option);
        const selected = selectedSet.has(option.value);
        const optionDisabled = !!option.disabled || (!selected && !canAdd);
        return <li key={option.value} id={`${listboxId}-option-${index}`} role="option" aria-selected={selected} aria-disabled={optionDisabled || undefined} data-active={index === activeIndex} className="udi-multiselect__option" onMouseDown={(event) => event.preventDefault()} onMouseEnter={() => !optionDisabled && setActiveIndex(index)} onClick={() => toggle(option)}>
          <span className="udi-multiselect__option-copy"><strong>{option.label}</strong>{option.description ? <small>{option.description}</small> : null}</span>
          <span className="udi-multiselect__check" aria-hidden="true">{selected ? "✓" : ""}</span>
        </li>;
      }) : <li className="udi-multiselect__message">{emptyMessage}</li>}
    </ul> : null}
    {maxSelected !== undefined ? <p className="udi-help">{selectedValues.length} of {maxSelected} selected</p> : null}
    {hint ? <p className="udi-help" id={hintId}>{hint}</p> : null}
    {error ? <p className="udi-error" id={errorId} aria-live="polite" aria-atomic="true">{error}</p> : null}
  </div>;
}
