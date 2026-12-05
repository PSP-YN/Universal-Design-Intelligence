"use client";

import { useEffect, useState } from "react";

type Theme = "system" | "light" | "dark";
type Density = "comfortable" | "compact";

function savedAppearance() {
  if (typeof window === "undefined") return { theme: "system" as Theme, density: "comfortable" as Density, highContrast: false };
  try {
    const value = localStorage.getItem("udi-appearance");
    if (!value) return { theme: "system" as Theme, density: "comfortable" as Density, highContrast: false };
    const saved = JSON.parse(value) as { theme?: Theme; density?: Density; highContrast?: boolean };
    return {
      theme: ["system", "light", "dark"].includes(saved.theme ?? "") ? saved.theme! : "system",
      density: ["comfortable", "compact"].includes(saved.density ?? "") ? saved.density! : "comfortable",
      highContrast: saved.highContrast === true,
    };
  } catch { return { theme: "system" as Theme, density: "comfortable" as Density, highContrast: false }; }
}

export function ThemeControls() {
  const [initial] = useState(savedAppearance);
  const [theme, setTheme] = useState<Theme>(initial.theme);
  const [density, setDensity] = useState<Density>(initial.density);
  const [highContrast, setHighContrast] = useState(initial.highContrast);

  useEffect(() => {
    const root = document.documentElement;
    if (theme === "system") root.removeAttribute("data-theme");
    else root.dataset.theme = theme;
    root.dataset.density = density === "comfortable" ? "comfortable" : "compact";
    if (highContrast) root.dataset.contrast = "high";
    else root.removeAttribute("data-contrast");
    try { localStorage.setItem("udi-appearance", JSON.stringify({ theme, density, highContrast })); } catch { /* Storage may be disabled. */ }
  }, [theme, density, highContrast]);

  return (
    <div className="udi-theme-controls" aria-label="Appearance settings">
      <label className="udi-theme-controls__field">
        <span>Theme</span>
        <select suppressHydrationWarning value={theme} onChange={(event) => setTheme(event.target.value as Theme)}>
          <option value="system">System</option>
          <option value="light">Light</option>
          <option value="dark">Dark</option>
        </select>
      </label>
      <label className="udi-theme-controls__field">
        <span>Density</span>
        <select suppressHydrationWarning value={density} onChange={(event) => setDensity(event.target.value as Density)}>
          <option value="comfortable">Comfortable</option>
          <option value="compact">Compact</option>
        </select>
      </label>
      <label className="udi-theme-controls__toggle">
        <input type="checkbox" suppressHydrationWarning checked={highContrast} onChange={(event) => setHighContrast(event.target.checked)} />
        <span>High contrast</span>
      </label>
    </div>
  );
}
