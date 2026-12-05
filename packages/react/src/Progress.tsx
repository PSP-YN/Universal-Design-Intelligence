import type { HTMLAttributes } from "react";
export interface ProgressProps extends Omit<HTMLAttributes<HTMLDivElement>, "aria-valuenow"> { value?: number; max?: number; label: string; showValue?: boolean; }
export function Progress({ value, max = 100, label, showValue = false, className = "", ...props }: ProgressProps) {
  const boundedMax = Number.isFinite(max) && max > 0 ? max : 100;
  const determinate = typeof value === "number" && Number.isFinite(value);
  const boundedValue = determinate ? Math.min(boundedMax, Math.max(0, value)) : undefined;
  const percentage = boundedValue === undefined ? undefined : Math.round((boundedValue / boundedMax) * 100);
  return <div {...props} className={["udi-progress", className].filter(Boolean).join(" ")}>
    <div className="udi-progress__label"><span>{label}</span>{showValue && percentage !== undefined ? <span>{percentage}%</span> : null}</div>
    <progress className="udi-progress__bar" aria-label={label} max={boundedMax} value={boundedValue} />
  </div>;
}
