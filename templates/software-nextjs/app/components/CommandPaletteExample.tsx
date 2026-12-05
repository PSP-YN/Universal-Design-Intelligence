"use client";

import { useCallback, useState } from "react";
import { Button, CommandPalette } from "@udi/react";

export function CommandPaletteExample() {
  const [open, setOpen] = useState(false);
  const [message, setMessage] = useState("No command selected yet.");
  const onOpenChange = useCallback((value: boolean) => setOpen(value), []);
  const commands = [
    { id: "new-project", label: "Create new project", description: "Start a workspace from a blank project.", group: "Workspace", keywords: ["new", "add", "workspace"], onSelect: () => setMessage("Create project selected. No project was created.") },
    { id: "open-settings", label: "Open settings", description: "Manage preferences and appearance.", group: "Workspace", keywords: ["preferences", "configuration"], onSelect: () => setMessage("Settings selected. No settings were changed.") },
    { id: "invite-member", label: "Invite team member", description: "Add a collaborator to this workspace.", group: "Workspace", keywords: ["user", "collaborator"], onSelect: () => setMessage("Invite member selected. No invitation was sent.") },
    { id: "view-shortcuts", label: "View keyboard shortcuts", description: "Review available keyboard controls.", group: "Help", keywords: ["keys", "hotkeys"], onSelect: () => setMessage("Keyboard shortcuts selected.") },
    { id: "unavailable", label: "Export audit archive", description: "Not enabled in this demonstration.", group: "Help", disabled: true, onSelect: () => setMessage("This action is unavailable.") },
  ];

  return (
    <div className="lab-stack">
      <div className="udi-cluster">
        <Button onClick={() => setOpen(true)}>Open command palette</Button>
        <span className="lab-note">Keyboard shortcut: Ctrl+K / ⌘K</span>
      </div>
      <p role="status" className="lab-note">{message}</p>
      <CommandPalette open={open} onOpenChange={onOpenChange} commands={commands} />
    </div>
  );
}
