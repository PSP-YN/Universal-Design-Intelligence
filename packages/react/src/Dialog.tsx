"use client";
import { useEffect, useId, useRef } from "react";
import type { ReactNode } from "react";
export interface DialogProps { open: boolean; onClose: () => void; title: string; description?: string; children: ReactNode; closeLabel?: string; }
export function Dialog({ open, onClose, title, description, children, closeLabel = "Close dialog" }: DialogProps) {
  const ref = useRef<HTMLDialogElement>(null);
  const titleId = useId(); const descriptionId = useId();
  useEffect(() => {
    const dialog = ref.current;
    if (!dialog) return;
    if (open && !dialog.open) dialog.showModal();
    else if (!open && dialog.open) dialog.close();
  }, [open]);
  return <dialog ref={ref} className="udi-dialog" aria-labelledby={titleId} aria-describedby={description ? descriptionId : undefined} onClose={onClose} onCancel={(event) => { event.preventDefault(); onClose(); }}>
    <div className="udi-dialog__header"><div><h2 id={titleId}>{title}</h2>{description ? <p id={descriptionId}>{description}</p> : null}</div><button className="udi-dialog__close" type="button" aria-label={closeLabel} onClick={onClose}>×</button></div>
    <div className="udi-dialog__body">{children}</div>
  </dialog>;
}
