import type { Metadata } from "next";
import { WorkspaceDashboard } from "./WorkspaceDashboard";

export const metadata: Metadata = {
  title: "Workspace overview",
  description: "A responsive enterprise workspace dashboard built with UDI.",
  alternates: { canonical: "/workspace" },
};

export default function WorkspacePage() { return <WorkspaceDashboard />; }
