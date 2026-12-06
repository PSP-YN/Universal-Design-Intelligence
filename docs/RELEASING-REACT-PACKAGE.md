# Releasing the UDI React package

## Distribution model

`@udi/react` is versioned independently and distributed as a local npm-compatible tarball. The Next.js starter consumes it through `file:../../packages/react`; external projects can install the generated `.tgz`. The package is not published to npm by default, and no registry token is required for the supported local workflow.

Current package version: `0.1.0`.

## Compatibility contract

- React is a peer dependency (`>=18`); test against the supported React versions before widening or narrowing this range.
- ESM entry point and TypeScript declarations are exported from `dist/`.
- `@udi/react/styles.css` and `@udi/react/tokens.css` are public CSS subpath exports.
- The package includes built output and its README only; source research, private books, local indexes and owner profile are not package contents.
- The package does not own routing, authentication, authorization, data persistence or server transport.

## Release checklist

1. Update `packages/react/package.json` version using SemVer and add a dated entry to `packages/react/CHANGELOG.md`.
2. Document breaking changes, migration steps and React compatibility.
3. Run the complete React tests and typecheck:

   ```bash
   pnpm --dir packages/react test
   pnpm --dir packages/react test:consumer
   ```

4. Run the Next.js starter typecheck, lint, production build and browser suite.
5. Inspect the packed tarball contents. Confirm it contains only `dist/` and the package README; no source corpus, private data, tests, local configuration or credentials.
6. Verify a clean external consumer can install the tarball, import the ESM exports, resolve TypeScript declarations and load both CSS subpaths.
7. Commit the release version and changelog together; tag the commit as `@udi/react-vX.Y.Z`.
8. Attach the `.tgz` to a GitHub Release if a downloadable artifact is useful. Keep npm publishing as a separate explicit decision requiring a configured registry and publish credentials.

## Local pack and install

```bash
pnpm --dir packages/react build
mkdir -p /tmp/udi-release
pnpm --dir packages/react pack --pack-destination /tmp/udi-release
pnpm add /tmp/udi-release/udi-react-0.1.0.tgz react react-dom
```

The exact tarball name follows the package manager's pack output; inspect it rather than assuming a filename.

## Versioning policy

- `0.x` — pre-1.0 development; breaking changes may occur in minor versions but must be documented.
- `1.0.0` — only after public API, accessibility, supported React matrix, styling/theming and migration contracts have been reviewed.
- `MAJOR` — incompatible public API or behavior change after 1.0.
- `MINOR` — backwards-compatible public component, hook or utility additions.
- `PATCH` — backwards-compatible bug fixes and documentation corrections.

Do not publish a version solely because CI is green. CI verifies automated behavior; it does not replace user research, assistive-technology validation or release review.
