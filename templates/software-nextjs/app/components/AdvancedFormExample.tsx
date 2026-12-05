"use client";

import { Button, Card, CheckboxField, FormErrorSummary, TextField, useForm } from "@udi/react";

interface SignupValues {
  name: string;
  email: string;
  workspace: string;
  accepted: boolean;
}

export function AdvancedFormExample() {
  const form = useForm<SignupValues>({
    initialValues: { name: "", email: "", workspace: "", accepted: false },
    validate: (values) => {
      const errors: Partial<Record<keyof SignupValues, string>> = {};
      if (!values.name.trim()) errors.name = "Enter your name.";
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(values.email)) errors.email = "Enter a valid email address.";
      if (values.workspace.trim().length < 3) errors.workspace = "Workspace name must contain at least 3 characters.";
      if (!values.accepted) errors.accepted = "Confirm that you understand this is a demonstration.";
      return errors;
    },
    validateField: async (name, value) => {
      if (name === "workspace" && String(value).toLowerCase() === "admin") {
        await new Promise((resolve) => setTimeout(resolve, 250));
        return "This workspace name is reserved.";
      }
      return undefined;
    },
    validateOnBlur: true,
    onSubmit: async (_values, helpers) => {
      await new Promise((resolve) => setTimeout(resolve, 450));
      helpers.setStatus("Validation and simulated submission succeeded. No information was transmitted.");
    },
  });

  const summaryErrors = ([
    ["name", "Full name"],
    ["email", "Email address"],
    ["workspace", "Workspace name"],
    ["accepted", "Demonstration acknowledgement"],
  ] as const).flatMap(([key, label]) => form.errors[key]
    ? [{ fieldId: `advanced-${key}`, label, message: form.errors[key]! }]
    : []);

  return (
    <Card>
      <form noValidate onSubmit={form.handleSubmit} className="lab-form">
        <FormErrorSummary errors={summaryErrors} focusOnMount />
        <TextField id="advanced-name" label="Full name" autoComplete="name" required {...form.getFieldProps("name")} error={form.touched.name ? form.errors.name : undefined} />
        <TextField id="advanced-email" label="Email address" type="email" autoComplete="email" required {...form.getFieldProps("email")} error={form.touched.email ? form.errors.email : undefined} />
        <TextField id="advanced-workspace" label="Workspace name" required {...form.getFieldProps("workspace")} hint="The name is checked asynchronously when the field loses focus." error={form.touched.workspace ? form.errors.workspace : undefined} />
        <CheckboxField id="advanced-accepted" label="I understand this is a local demonstration." {...form.getCheckboxFieldProps("accepted")} error={form.touched.accepted ? form.errors.accepted : undefined} />
        <div className="udi-cluster">
          <Button type="submit" loading={form.isSubmitting}>Create demo workspace</Button>
          <Button type="button" variant="secondary" onClick={form.resetForm}>Reset</Button>
        </div>
        {form.status ? <p role="status">{form.status}</p> : null}
      </form>
    </Card>
  );
}
