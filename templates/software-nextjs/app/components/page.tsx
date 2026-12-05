import type { Metadata } from "next";
import Link from "next/link";
import { ComponentLab } from "./ComponentLab";
export const metadata: Metadata = { title: "Component library", description: "Interactive accessible React component examples.", alternates: { canonical: "/components" } };
export default function ComponentsPage() { return <main><div className="lab-topbar udi-container"><Link href="/">← Back to starter</Link></div><ComponentLab /></main>; }
