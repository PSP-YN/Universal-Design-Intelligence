import type { Metadata, Viewport } from "next";
import "@udi/react/tokens.css";
import "@udi/react/styles.css";
import "./globals.css";

const siteUrl = process.env.NEXT_PUBLIC_SITE_URL ?? "https://example.com";

export const metadata: Metadata = {
  metadataBase: new URL(siteUrl),
  title: {
    default: "UDI Software Starter",
    template: "%s | UDI Software Starter",
  },
  description: "A production-minded Next.js starter built with the UDI design system.",
  applicationName: "UDI Software Starter",
  alternates: { canonical: "/" },
  openGraph: {
    type: "website",
    title: "UDI Software Starter",
    description: "A production-minded Next.js starter built with the UDI design system.",
    siteName: "UDI Software Starter",
  },
  twitter: {
    card: "summary_large_image",
    title: "UDI Software Starter",
    description: "A production-minded Next.js starter built with the UDI design system.",
  },
  robots: { index: true, follow: true },
};

export const viewport: Viewport = {
  width: "device-width",
  initialScale: 1,
  themeColor: [{ media: "(prefers-color-scheme: light)", color: "#f7f7f5" }, { media: "(prefers-color-scheme: dark)", color: "#171a17" }],
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en" data-scroll-behavior="smooth" suppressHydrationWarning>
      <head>
        <script dangerouslySetInnerHTML={{ __html: `try { const p = JSON.parse(localStorage.getItem("udi-appearance") || "{}"); const r = document.documentElement; if (p.theme === "dark" || p.theme === "light") r.dataset.theme = p.theme; if (p.density === "compact") r.dataset.density = "compact"; if (p.highContrast) r.dataset.contrast = "high"; } catch {}` }} />
      </head>
      <body>{children}</body>
    </html>
  );
}
