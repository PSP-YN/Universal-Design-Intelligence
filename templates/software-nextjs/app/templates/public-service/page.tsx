import type { Metadata } from "next";
import Link from "next/link";
import PublicServiceDemo from "./PublicServiceDemo";
export const metadata: Metadata = {
 title: "Public service portal template | UDI",
 description: "A bilingual, low-bandwidth-friendly public service portal demo with service discovery, preparation guidance and transparent sample status.",
 alternates: { canonical: "/templates/public-service" },
 openGraph: { title: "Public service portal template", description: "A bilingual and accessible public service portal starter.", type: "website" },
};
export default function PublicServicePage() {
 return <><PublicServiceDemo/><div className="ps-template-note"><Link href="/resources">UDI resources and standards ↗</Link><span>Developers: read the public-service template guide before connecting real services.</span></div></>;
}
