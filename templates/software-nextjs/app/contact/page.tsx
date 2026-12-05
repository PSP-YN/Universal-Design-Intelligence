import type { Metadata } from "next";
import Link from "next/link";
export const metadata: Metadata = { title: "Contact", description: "Contact the product team.", alternates: { canonical: "/contact" } };
export default function ContactPage() {
  return <main className="udi-container contact-page"><p className="eyebrow">NEXT STEP</p><h1>Define the problem before the interface.</h1><p>This route is a working placeholder. Connect a validated contact workflow before collecting personal information.</p><Link className="udi-button udi-button--secondary" href="/">Back to home</Link></main>;
}
