#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PACKAGE="$ROOT/packages/react"
TMP="$(mktemp -d "${TMPDIR:-/tmp}/udi-consumer.XXXXXX")"
trap 'rm -rf "$TMP"' EXIT
cd "$PACKAGE"
pnpm build
pnpm pack --pack-destination "$TMP" --silent
TARBALL="$(find "$TMP" -maxdepth 1 -name '*.tgz' -print -quit)"
if [[ -z "$TARBALL" ]]; then echo "Package tarball was not created" >&2; exit 1; fi
cat > "$TMP/package.json" <<JSON
{"name":"udi-packed-consumer-check","version":"1.0.0","private":true,"type":"module","scripts":{"typecheck":"tsc --noEmit"},"dependencies":{"@udi/react":"file:$TARBALL","react":"19.3.1","react-dom":"19.3.1"},"devDependencies":{"@types/react":"19.3.3","@types/react-dom":"19.3.0","typescript":"7.0.2"}}
JSON
cat > "$TMP/tsconfig.json" <<'JSON'
{"compilerOptions":{"target":"ES2022","module":"ESNext","moduleResolution":"Bundler","jsx":"react-jsx","strict":true,"skipLibCheck":true,"noEmit":true},"include":["src/**/*"]}
JSON
mkdir -p "$TMP/src"
cat > "$TMP/src/index.tsx" <<'TSX'
import "@udi/react/tokens.css";
import "@udi/react/styles.css";
import { Alert, Button, Card, ComboboxField, QueryClient, useForm, useUrlTableState } from "@udi/react";
import type { ReactNode } from "react";
export function Consumer(): ReactNode {
  const client = new QueryClient();
  const form = useForm({ initialValues: { name: "" }, onSubmit: async () => {} });
  const url = useUrlTableState();
  void client; void form; void url;
  return <Card><Alert title="Ready">Package loaded</Alert><Button>Save</Button><ComboboxField label="Owner" options={[{ value: "one", label: "One" }]} /></Card>;
}
TSX
pnpm --dir "$TMP" install --no-frozen-lockfile
pnpm --dir "$TMP" typecheck
cd "$TMP"
node --input-type=module -e "import('@udi/react').then(m=>{for(const n of ['Button','Card','ComboboxField','QueryClient','useForm','useUrlTableState']) if(!m[n]) throw Error('Missing '+n); console.log('UDI packed consumer: ESM exports passed')})" -- "$TMP"
for file in tokens.css styles.css; do test -s "$TMP/node_modules/@udi/react/dist/$file" || { echo "Missing packaged $file" >&2; exit 1; }; done
echo "UDI packed consumer: TypeScript imports and CSS exports passed"
