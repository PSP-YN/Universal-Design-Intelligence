# @udi/react

React adapter for UDI's framework-neutral design tokens, accessible components and async query utilities.

## Local package usage

This package is currently local and unpublished. It supports React 18+ and React 19. For a standalone consumer, build and pack it with `pnpm build && pnpm pack`; install the generated `.tgz` alongside `react` and `react-dom` (for example, `pnpm add ./udi-react-0.1.0.tgz react react-dom`). The package includes ESM JavaScript, TypeScript declarations and both CSS files. Import the CSS once in the application entry point:

```tsx
import "@udi/react/tokens.css";
import "@udi/react/styles.css";
import { Alert, Badge, Button, Card, ComboboxField, DateTimeField, MultiSelectField, DataTable, TextField, QueryClient, useAsyncQuery } from "@udi/react";
```

## Async query layer

Create one QueryClient per application (or per isolated application/test scope), then provide it to hooks:

```tsx
import { QueryClient, useAsyncQuery } from "@udi/react";

const queryClient = new QueryClient({ maxEntries: 100 });

function UserList() {
  const users = useAsyncQuery(queryClient, {
    queryKey: ["users", { page: 1 }],
    queryFn: async ({ signal }) => {
      const response = await fetch("/api/users?page=1", { signal });
      if (!response.ok) throw new Error("Could not load users");
      return response.json() as Promise<Array<{ id: string; name: string }>>;
    },
    staleTime: 30_000,
    cacheTime: 5 * 60_000,
    retry: 2,
  });

  if (users.status === "loading") return <p>Loading users…</p>;
  if (users.status === "error") return <p role="alert">Unable to load users.</p>;
  return <ul>{(users.data ?? []).map((user) => <li key={user.id}>{user.name}</li>)}</ul>;
}
```

### QueryClient API

- `fetchQuery({ queryKey, queryFn, staleTime, cacheTime, retry, retryDelay })`: fetches, deduplicates in-flight work, reuses fresh cached data and retries bounded failures.
- `getSnapshot(queryKey)` and `subscribe(queryKey, listener)`: read/subscribe to the immutable query snapshot.
- `setQueryData(key, valueOrUpdater)`: synchronously update cached data and cancel an older request for that key.
- `invalidateQueries(prefix)`: mark matching entries stale while retaining their data.
- `cancelQueries(prefix)`: abort matching work and prevent late results from updating cache state.
- `removeQueries(prefix)` / `clear()`: abort and remove matching entries.
- `useAsyncQuery(client, options)`: React hook exposing `status`, `data`, `error`, `isFetching`, `updatedAt`, and `refetch()`.

Query keys must contain serializable primitives, arrays and plain objects. Object keys are sorted during hashing. Include every variable that changes the query result in the key. Pass the provided AbortSignal to fetch or another abort-aware transport. A query function that ignores the signal cannot be forcibly stopped, but its late result is prevented from replacing state after cancellation or a newer request. `useAsyncQuery` subscribes as an observer; when the final observer for a key leaves because a component unmounts or changes keys, the client aborts that key's in-flight request. Shared requests remain active while at least one observer is subscribed.

Cache behavior: staleTime defaults to zero; cacheTime defaults to five minutes; maxEntries defaults to 100. Expired entries are removed on read and inactive entries are evicted when the configured bound is exceeded. This intentionally small client does not provide persistence, background polling, focus/reconnect refetching, mutation orchestration, devtools or cross-tab synchronization; it is not a drop-in replacement for TanStack Query.

## Form lifecycle hook

`useForm<T>` is a dependency-free state and validation hook for controlled React forms. It exposes `values`, `errors`, `touched`, `isSubmitting`, `status`, `getFieldProps`, `getCheckboxFieldProps`, `handleChange`, `handleBlur`, `handleSubmit`, field setters and `resetForm`.

```tsx
const form = useForm({
  initialValues: { email: "", accepted: false },
  validate: (values) => values.email.includes("@") ? {} : { email: "Enter a valid email." },
  validateField: async (name, value) => name === "workspace" && value === "admin"
    ? "This workspace name is reserved."
    : undefined,
  validateOnBlur: true,
  onSubmit: async (values, helpers) => {
    await saveToYourApi(values);
    helpers.setStatus("Saved successfully.");
  },
});

<TextField label="Email" type="email" {...form.getFieldProps("email")} error={form.touched.email ? form.errors.email : undefined} />
<CheckboxField label="Accept terms" {...form.getCheckboxFieldProps("accepted")} />
```

Full-form and field validators may be synchronous or asynchronous. Field validation uses per-field revisions so an older response cannot overwrite a newer value; rejected field validators return an actionable field error. Submission marks fields touched, runs full validation, blocks duplicate concurrent submissions, exposes pending state, and captures thrown submit errors in `status`. `resetForm` restores the initial values and clears errors/touched/status. The application owns schema choice, server transport, authorization, and persistence; this hook does not replace a schema validator or server-side validation.

## URL-synchronized table state

`useUrlTableState` keeps common server-driven table state in the browser URL without coupling the table to a router or data-fetching library. It returns `{ state, updateState, resetState }`, where `state` contains `query`, zero-based `pageIndex`, `pageSize`, and nullable `sort`.

```tsx
const { state, updateState, resetState } = useUrlTableState({
  defaultPageSize: 25,
  pageSizes: [10, 25, 50],
  sortKeys: ["name", "createdAt"],
});

// Search changes should normally reset pagination.
updateState({ query: "open projects", pageIndex: 0 });
updateState({ sort: { key: "name", direction: "ascending" }, pageIndex: 0 });
updateState({ pageIndex: state.pageIndex + 1 });
// Use replace mode for high-frequency updates such as debounced search typing.
updateState({ query: "open projects" }, "replace");
resetState();
```

Defaults use `q`, `page`, `pageSize`, `sort`, and `direction` query parameters. The URL page is one-based while the returned page index is zero-based. Existing unrelated parameters and the hash are preserved. Updates use `history.pushState` by default (`replaceState` when requested); browser Back/Forward restores state through `popstate`. The first client effect reads the URL, keeping server-rendered output deterministic. `pageSizes`, `sortKeys`, and `paramNames` are optional constraints/configuration. Pure `parseTableUrlState` and `writeTableUrlState` helpers are exported for non-React integrations and testing.

This hook does not fetch data, debounce input, validate server permissions, or know the total page count. The application must coordinate query changes with its request layer and reset/clamp pages when filters or result counts change. For App Router applications, it uses the browser History API directly and does not require `useSearchParams`.

## Component usage

```tsx
<Container>
  <Stack>
    <h1>Manage your workspace</h1>
    <TextField label="Workspace name" hint="Use a name your team recognizes." />
    <DateTimeField label="Release date" type="date" min="2026-01-01" />
    <DateTimeField label="Review time" type="time" step={900} />
    <Cluster>
      <Button type="submit">Save workspace</Button>
      <Button variant="secondary">Cancel</Button>
      <Badge variant="success">Connected</Badge>
    </Cluster>
    <Card>Project overview</Card>
  </Stack>
</Container>
```

## Accessibility and interaction contract

- Alert provides status semantics by default; critical danger messages use `role="alert"`.
- Spinner includes an accessible status label and respects reduced-motion preferences.
- Tabs implements the tablist/tab/tabpanel pattern, roving focus, Arrow keys, Home/End, disabled tabs and automatic/manual activation.
- Dialog uses the native modal `<dialog>` element, labels the dialog, supports Escape cancellation and delegates controlled open state to the parent.
- DataTable renders a caption, scoped column headers, stable row keys and an explicit empty state.
- SelectField, TextareaField, CheckboxField and DateTimeField provide visible labels, hint/error association and native form semantics. DateTimeField wraps native date, time, datetime-local, month and week inputs. Date/time values are timezone-naive strings; timezone conversion and validation remain application-owned. Browsers without a native month/week picker may fall back to text input.
- Progress uses the native `<progress>` element; omit `value` for an indeterminate state.
- DataTable uses a native table (not an ARIA grid) and supports client-side sorting, search, pagination, optional row selection and bulk actions.

## Component contract

- Button defaults to `type="button"`; set `type="submit"` explicitly inside forms.
- Loading disables the button and exposes `aria-busy`.
- TextField requires a visible label and associates hint/error text through `aria-describedby`.
- Badge variants are not a replacement for text labels or accessible status announcements.
- Import both token and component styles once. Product teams should customize semantic tokens to match their own brand.

## Navigation, theme and density

Breadcrumbs renders a labelled navigation landmark and ordered list. Pagination renders labelled previous/next controls and current-page semantics. Theme tokens support light, dark, system-preference, high-contrast and compact-density modes through root data attributes. Theme controls and persistence belong to the consuming application.

## DropdownMenu

DropdownMenu supports Arrow Up/Down, Home/End, Escape with trigger-focus restoration, outside pointer/focus dismissal, disabled-item skipping and focus on the first enabled item when opened. Use it for a short list of actions, not site navigation.

## DataTable

DataTable uses a native HTML table. It supports client-side search, per-column text filters, sorting, pagination, page-size selection, loading/error/empty states and optional row selection. Server-driven global/per-column filtering, sorting and pagination are controlled by the parent through the manual modes and callbacks; pass only the current server page. The parent owns transport and query state. Pair it with QueryClient/useAsyncQuery for abort-aware fetching and stale-response protection. For server-wide selection, keep selected keys in the parent and provide `getSelectedRows(keys)` to resolve the complete selected record set for bulk actions; without that resolver, callbacks contain only rows currently supplied to the table.

## FormErrorSummary

FormErrorSummary accepts `{ fieldId, label, message }` errors, renders only when errors exist, and provides focusable links to invalid controls. It complements field-level errors and does not own validation or submission.

## Status

Version 0.1.0. Starter primitives and a small async query client. Application-level tests, browser verification, accessibility review, visual regression and security review are required before being called stable.


## CommandPalette

CommandPalette is a controlled, searchable action launcher built on the native modal `<dialog>` element. Supply `open`, `onOpenChange`, and a list of commands with stable `id`, `label`, and `onSelect` fields. Optional `description`, `keywords`, `group`, and `disabled` fields refine discovery and behavior.

- Ctrl+K / ⌘K opens the palette by default; set `enableGlobalShortcut={false}` to disable the global listener.
- Arrow Up/Down wraps through results; Home/End jump to the first/last result; Enter selects an enabled command; Escape closes.
- Search matches label, description and keywords; results are ranked with label matches first and grouped by their declared group.
- The input exposes combobox/listbox semantics and active-descendant state. Native modal behavior provides focus containment and focus restoration.
- Disabled commands remain discoverable but cannot execute.
- This component does not implement routing, permissions, authorization or command execution; the application owns those responsibilities.

Example:

```tsx
const [open, setOpen] = useState(false);
<CommandPalette
  open={open}
  onOpenChange={setOpen}
  commands={[
    { id: "new", label: "Create project", group: "Workspace", onSelect: createProject },
    { id: "settings", label: "Open settings", keywords: ["preferences"], onSelect: openSettings },
  ]}
/>
```


## AppShell

`AppShell` is a router-agnostic responsive application frame. Pass `brand`, grouped `navigation` items, `activeHref`, `pageTitle`, optional workspace/page descriptions, breadcrumbs, header actions, sidebar footer and page children. Navigation links expose `aria-current="page"`; nested section matching is supported. Desktop uses a persistent sidebar, while narrow viewports use a native modal navigation dialog with Escape handling and focus restoration. The app shell does not implement authentication, authorization, route loading, or a navigation data source. Keep data-fetching and router concerns in the consuming application.

`AppShell` and `DataTable` are client components. Keep event handlers and DataTable render callbacks inside client components; do not pass functions from Server Components across the React Server Component boundary. Static page content can be passed as children.


## Searchable combobox

`ComboboxField` is a searchable single-select control for a bounded option list. It supports controlled (`value`/`onChange`) and uncontrolled (`defaultValue`) usage, optional option descriptions, disabled options, loading and empty states, and field hint/error messaging.

```tsx
<ComboboxField
  label="Project owner"
  value={ownerId}
  onChange={setOwnerId}
  options={[
    { value: "alex", label: "Alex Morgan", description: "Design systems" },
    { value: "sam", label: "Sam Rivera", description: "Frontend engineering" },
    { value: "guest", label: "Guest", disabled: true },
  ]}
  hint="Search by name or role."
/>
```

The field implements the ARIA combobox/listbox pattern with active-descendant state, case-insensitive filtering, Arrow Up/Down, Home/End, Enter and Escape. For remote datasets, debounce and fetch options in the consuming application and pass `loading`; this component intentionally does not own network requests or virtualization.


## Searchable multi-select

`MultiSelectField` is a searchable multi-select for bounded option sets. It supports controlled (`value`/`onChange`) and uncontrolled (`defaultValue`) arrays, removable selected-value chips, optional descriptions, disabled options, hint/error messaging and an optional `maxSelected` limit. It exposes a combobox input controlling an ARIA listbox with `aria-multiselectable="true"`.

```tsx
<MultiSelectField
  label="Project team"
  value={teamIds}
  onChange={setTeamIds}
  maxSelected={4}
  options={[
    { value: "alex", label: "Alex Morgan", description: "Design systems" },
    { value: "sam", label: "Sam Rivera", description: "Frontend engineering" },
    { value: "guest", label: "Guest", disabled: true },
  ]}
  hint="Choose up to four collaborators."
/>
```

Keyboard behavior: Arrow Up/Down moves through enabled options, Home/End moves to the first/last enabled option, Enter toggles the active option, Escape closes the list, and Backspace with an empty query removes the last selected value. Each selected chip has a labelled remove button. The component filters only the supplied local options; remote search, debouncing, virtualization and server-side validation remain application responsibilities.


## Standalone consumer verification

From the repository root, run `cd packages/react && pnpm test:consumer`. This builds a tarball, installs it into a clean temporary project, typechecks real imports and verifies the CSS exports. This validates local package distribution; it does not publish to npm.
