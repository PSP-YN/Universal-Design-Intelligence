import assert from "node:assert/strict";
import React from "react";
import { renderToStaticMarkup } from "react-dom/server";
import { Alert, Badge, Breadcrumbs, Button, Card, CheckboxField, DataTable, DateTimeField, Dialog, DropdownMenu, FormErrorSummary, Pagination, Progress, ComboboxField, MultiSelectField, SelectField, Spinner, Tabs, TextareaField, TextField } from "../dist/index.js";

const html = renderToStaticMarkup(
  React.createElement(
    "main",
    null,
    React.createElement(Button, { loading: true }, "Save"),
    React.createElement(TextField, {
      label: "Email address",
      hint: "Use an address you can access.",
      error: "This field is required.",
      type: "email",
    }),
    React.createElement(DateTimeField, { label: "Release date", type: "date", defaultValue: "2026-12-15", min: "2026-01-01", hint: "Choose a release date." }),
    React.createElement(DateTimeField, { label: "Review time", type: "time", defaultValue: "14:30", step: 900 }),
    React.createElement(FormErrorSummary, {
      errors: [{ fieldId: "email", label: "Email address", message: "Enter a valid email address." }],
    }),
    React.createElement(Badge, { variant: "success" }, "Connected"),
    React.createElement(Card, null, "Project overview"),
    React.createElement(Alert, { variant: "danger", title: "Save failed" }, "Try again."),
    React.createElement(Spinner, { label: "Loading records" }),
    React.createElement(Tabs, { label: "Example tabs", items: [{ id: "one", label: "One", content: "First panel" }, { id: "two", label: "Two", content: "Second panel" }] }),
    React.createElement(Dialog, { open: true, onClose: () => {}, title: "Confirm action" }, "Dialog content"),
    React.createElement(SelectField, { label: "Project status", options: [{ value: "ready", label: "Ready" }], hint: "Choose the current state." }),
    React.createElement(ComboboxField, { label: "Owner", options: [{ value: "alex", label: "Alex Morgan", description: "Design" }], defaultValue: "alex" }),
    React.createElement(MultiSelectField, { label: "Project team", options: [{ value: "alex", label: "Alex Morgan" }, { value: "sam", label: "Sam Rivera" }], defaultValue: ["sam"], maxSelected: 2 }),
    React.createElement(TextareaField, { label: "Project notes", error: "Add a short note." }),
    React.createElement(CheckboxField, { label: "I agree to the project terms.", hint: "Required to continue.", required: true }),
    React.createElement(Progress, { label: "Upload progress", value: 65, showValue: true }),
    React.createElement(DropdownMenu, { label: "Actions", items: [{ id: "edit", label: "Edit", onSelect: () => {} }] }),
    React.createElement(Breadcrumbs, { items: [{ label: "Home", href: "/" }, { label: "Projects", href: "/projects" }, { label: "Current project" }] }),
    React.createElement(Pagination, { currentPage: 3, totalPages: 10, onPageChange: () => {} }),
    React.createElement(DataTable, { caption: "Work items", rows: [{ id: "1", name: "Example" }], getRowKey: (row) => row.id, searchable: true, columns: [{ key: "name", header: "Name", sortable: true, sortValue: (row) => row.name, render: (row) => row.name }] }),
  ),
);

assert.match(html, /<button[^>]*disabled=""[^>]*aria-busy="true"/);
assert.match(html, /Save/);
assert.match(html, /<label[^>]*for="[^"]+"[^>]*>Email address<\/label>/);
assert.match(html, /aria-invalid="true"/);
assert.match(html, /This field is required\./);
assert.match(html, /Use an address you can access\./);
assert.match(html, /type="date"/);
assert.match(html, /min="2026-01-01"/);
assert.match(html, /type="time"/);
assert.match(html, /step="900"/);
assert.match(html, /Choose a release date\./);
assert.match(html, /udi-badge--success/);
assert.match(html, /udi-card/);
assert.match(html, /role="alert"/);
assert.match(html, /Loading records/);
assert.match(html, /role="tablist"/);
assert.match(html, /role="tabpanel"/);
assert.match(html, /<dialog[^>]*aria-labelledby/);
assert.match(html, /aria-haspopup="menu"/);
assert.match(html, /aria-expanded="false"/);
assert.match(html, /Actions/);
assert.match(html, /<nav aria-label="Breadcrumb"/);
assert.match(html, /aria-current="page">Current project/);
assert.match(html, /<nav aria-label="Pagination"/);
assert.match(html, /aria-current="page"/);
assert.match(html, /Page 10/);
assert.match(html, /<table/);
assert.match(html, /Work items/);
assert.match(html, /<th[^>]*scope="col"/);
assert.match(html, /class="udi-table__sort"/);
assert.match(html, /<label[^>]*>Project status<\/label>/);
assert.match(html, /role="combobox"/);
assert.match(html, /Alex Morgan/);
assert.match(html, /role="combobox" aria-label="Project team"/);
assert.match(html, /Sam Rivera/);
assert.match(html, /Remove Sam Rivera/);
assert.match(html, /<textarea/);
assert.match(html, /type="checkbox"/);
assert.match(html, /<progress[^>]*aria-label="Upload progress"/);
assert.match(html, /udi-form-error-summary/);
assert.match(html, /Email address: Enter a valid email address\./);
assert.match(html, /href="#email"/);
console.log("UDI React SSR smoke: 42 assertions passed.");
