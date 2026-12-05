import assert from "node:assert/strict";
import React from "react";
import { renderToStaticMarkup } from "react-dom/server";
import { useForm } from "../dist/useForm.js";

// SSR smoke: hook can initialize without browser globals or effects.
function Probe() {
  const form = useForm({
    initialValues: { email: "", accepted: false },
    validate: (values) => values.email ? {} : { email: "Email is required." },
    onSubmit: () => {},
  });
  return React.createElement("output", null, JSON.stringify({
    values: form.values,
    errors: form.errors,
    submitting: form.isSubmitting,
    emailName: form.getFieldProps("email").name,
  }));
}
const html = renderToStaticMarkup(React.createElement(Probe));
assert.match(html, /&quot;email&quot;:&quot;&quot;/);
assert.match(html, /&quot;accepted&quot;:false/);
assert.match(html, /&quot;emailName&quot;:&quot;email&quot;/);
console.log("UDI form hook: 3 SSR assertions passed.");
