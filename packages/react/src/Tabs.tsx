"use client";
import { useId, useRef, useState } from "react";
import type { KeyboardEvent, ReactNode } from "react";
export interface TabItem { id: string; label: string; content: ReactNode; disabled?: boolean; }
export interface TabsProps { items: TabItem[]; defaultValue?: string; label: string; activationMode?: "automatic" | "manual"; }
export function Tabs({ items, defaultValue, label, activationMode = "automatic" }: TabsProps) {
  const baseId = useId();
  const enabled = items.filter((item) => !item.disabled);
  const initial = enabled.some((item) => item.id === defaultValue) ? defaultValue! : enabled[0]?.id;
  const [active, setActive] = useState(initial ?? "");
  const [focused, setFocused] = useState(active);
  const refs = useRef<Array<HTMLButtonElement | null>>([]);
  if (items.length === 0 || enabled.length === 0) return null;
  const activate = (id: string) => { setFocused(id); if (activationMode === "automatic") setActive(id); };
  const onKeyDown = (event: KeyboardEvent<HTMLButtonElement>, index: number) => {
    let next = index;
    let direction = 1;
    if (event.key === "Home") next = items.findIndex((item) => !item.disabled);
    else if (event.key === "End") next = items.map((item) => !item.disabled).lastIndexOf(true);
    else if (event.key === "ArrowRight") next = (index + 1) % items.length;
    else if (event.key === "ArrowLeft") { next = (index - 1 + items.length) % items.length; direction = -1; }
    else if (event.key === "Enter" || event.key === " ") { if (activationMode === "manual") setActive(items[index]!.id); return; }
    else return;
    event.preventDefault();
    for (let step = 0; step < items.length; step++) {
      const candidate = items[(next + direction * step + items.length * 2) % items.length]!;
      if (!candidate.disabled) { next = items.indexOf(candidate); break; }
    }
    const target = items[next]!;
    setFocused(target.id); refs.current[next]?.focus();
    if (activationMode === "automatic") setActive(target.id);
  };
  const selected = items.find((item) => item.id === active && !item.disabled) ?? enabled[0]!;
  return <div className="udi-tabs">
    <div className="udi-tab-list" role="tablist" aria-label={label}>
      {items.map((item, index) => <button key={item.id} ref={(node) => { refs.current[index] = node; }} type="button" role="tab" id={`${baseId}-tab-${item.id}`} aria-controls={`${baseId}-panel-${item.id}`} aria-selected={selected.id === item.id} tabIndex={focused === item.id ? 0 : -1} disabled={item.disabled} onFocus={() => setFocused(item.id)} onClick={() => { setFocused(item.id); setActive(item.id); }} onKeyDown={(event) => onKeyDown(event, index)}>{item.label}</button>)}
    </div>
    <div className="udi-tab-panel" role="tabpanel" id={`${baseId}-panel-${selected.id}`} aria-labelledby={`${baseId}-tab-${selected.id}`} tabIndex={0}>{selected.content}</div>
  </div>;
}
