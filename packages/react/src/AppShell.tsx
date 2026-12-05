"use client";

import { useEffect, useId, useRef, useState } from "react";
import type { ReactNode } from "react";

export interface AppShellNavItem {
  id: string;
  label: string;
  href: string;
  icon?: ReactNode;
  group?: string;
  badge?: ReactNode;
  description?: string;
}

export interface AppShellProps {
  brand: ReactNode;
  navigation: AppShellNavItem[];
  activeHref: string;
  pageTitle: string;
  pageDescription?: string;
  workspaceName?: string;
  headerActions?: ReactNode;
  sidebarFooter?: ReactNode;
  breadcrumbs?: ReactNode;
  children: ReactNode;
  sidebarLabel?: string;
  mobileMenuLabel?: string;
  skipLinkLabel?: string;
}

/**
 * Responsive application shell with a persistent desktop sidebar and a native
 * modal navigation drawer on small screens. Route matching is explicit through
 * activeHref; the component does not depend on a router.
 */
export function AppShell({
  brand,
  navigation,
  activeHref,
  pageTitle,
  pageDescription,
  workspaceName,
  headerActions,
  sidebarFooter,
  breadcrumbs,
  children,
  sidebarLabel = "Primary navigation",
  mobileMenuLabel = "Menu, open navigation",
  skipLinkLabel = "Skip to main content",
}: AppShellProps) {
  const [mobileOpen, setMobileOpen] = useState(false);
  const dialogRef = useRef<HTMLDialogElement>(null);
  const titleId = useId();
  const dialogTitleId = useId();
  const mobileDialogId = useId();

  useEffect(() => {
    const dialog = dialogRef.current;
    if (!dialog) return;
    if (mobileOpen && !dialog.open) {
      dialog.showModal();
      requestAnimationFrame(() => dialog.querySelector<HTMLElement>(".udi-app-shell__nav a")?.focus());
    } else if (!mobileOpen && dialog.open) {
      dialog.close();
    }
  }, [mobileOpen]);

  const isActive = (href: string) => activeHref === href || (href !== "/" && activeHref.startsWith(href.endsWith("/") ? href : href + "/") && href.split("/").filter(Boolean).length > 1);

  const renderNavigation = (mobile = false) => {
    const groups = new Map<string, AppShellNavItem[]>();
    navigation.forEach((item) => {
      const group = item.group ?? "Workspace";
      groups.set(group, [...(groups.get(group) ?? []), item]);
    });

    return (
      <nav className="udi-app-shell__nav" aria-label={sidebarLabel}>
        {Array.from(groups.entries()).map(([group, items]) => (
          <div className="udi-app-shell__nav-group" key={group}>
            <h2 className="udi-app-shell__nav-heading">{group}</h2>
            <ul>
              {items.map((item) => {
                const current = isActive(item.href);
                return (
                  <li key={item.id}>
                    <a
                      href={item.href}
                      className="udi-app-shell__nav-link"
                      aria-current={current ? "page" : undefined}
                      onClick={mobile ? () => setMobileOpen(false) : undefined}
                    >
                      {item.icon ? <span className="udi-app-shell__nav-icon" aria-hidden="true">{item.icon}</span> : null}
                      <span className="udi-app-shell__nav-copy">
                        <span className="udi-app-shell__nav-label">{item.label}</span>
                        {item.description ? <span className="udi-app-shell__nav-description">{item.description}</span> : null}
                      </span>
                      {item.badge ? <span className="udi-app-shell__nav-badge">{item.badge}</span> : null}
                    </a>
                  </li>
                );
              })}
            </ul>
          </div>
        ))}
      </nav>
    );
  };

  return (
    <div className="udi-app-shell">
      <a className="udi-app-shell__skip" href="#udi-app-main">{skipLinkLabel}</a>
      <aside className="udi-app-shell__sidebar" aria-label={sidebarLabel}>
        <div className="udi-app-shell__brand">{brand}</div>
        {workspaceName ? <div className="udi-app-shell__workspace"><span className="udi-app-shell__workspace-mark" aria-hidden="true">{workspaceName.slice(0, 1).toUpperCase()}</span><span><strong>{workspaceName}</strong><small>Workspace</small></span></div> : null}
        {renderNavigation()}
        {sidebarFooter ? <div className="udi-app-shell__sidebar-footer">{sidebarFooter}</div> : null}
      </aside>

      <div className="udi-app-shell__main">
        <header className="udi-app-shell__topbar">
          <button
            className="udi-app-shell__menu-trigger"
            type="button"
            aria-haspopup="dialog"
            aria-expanded={mobileOpen}
            aria-controls={mobileDialogId}
            aria-label={mobileMenuLabel}
            onClick={() => setMobileOpen(true)}
          >
            <span aria-hidden="true">☰</span><span>Menu</span>
          </button>
          <div className="udi-app-shell__topbar-title">
            <span className="udi-app-shell__topbar-context">{workspaceName ?? "Workspace"}</span>
            <span aria-hidden="true">/</span>
            <span>{pageTitle}</span>
          </div>
          <div className="udi-app-shell__topbar-actions">{headerActions}</div>
        </header>

        <main id="udi-app-main" className="udi-app-shell__content" aria-labelledby={titleId}>
          {breadcrumbs ? <div className="udi-app-shell__breadcrumbs">{breadcrumbs}</div> : null}
          <div className="udi-app-shell__page-heading">
            <div><p className="udi-app-shell__eyebrow">{workspaceName ?? "Workspace"} / OVERVIEW</p><h1 id={titleId}>{pageTitle}</h1>{pageDescription ? <p>{pageDescription}</p> : null}</div>
          </div>
          <div className="udi-app-shell__page-content">{children}</div>
        </main>
      </div>

      <dialog
        ref={dialogRef}
        id={mobileDialogId}
        className="udi-app-shell__mobile-dialog"
        aria-labelledby={dialogTitleId}
        onClose={() => setMobileOpen(false)}
        onCancel={(event) => { event.preventDefault(); setMobileOpen(false); }}
        onClick={(event) => { if (event.target === event.currentTarget) setMobileOpen(false); }}
      >
        <div className="udi-app-shell__mobile-header">
          <h2 id={dialogTitleId}>Navigation</h2>
          <button type="button" className="udi-app-shell__mobile-close" aria-label="Close navigation" onClick={() => setMobileOpen(false)}>×</button>
        </div>
        {workspaceName ? <div className="udi-app-shell__workspace"><span className="udi-app-shell__workspace-mark" aria-hidden="true">{workspaceName.slice(0, 1).toUpperCase()}</span><span><strong>{workspaceName}</strong><small>Workspace</small></span></div> : null}
        {renderNavigation(true)}
        {sidebarFooter ? <div className="udi-app-shell__sidebar-footer">{sidebarFooter}</div> : null}
      </dialog>
    </div>
  );
}
