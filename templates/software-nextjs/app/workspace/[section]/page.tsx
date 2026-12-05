import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { AppShell, Badge, Breadcrumbs, Card } from "@udi/react";
import { ThemeControls } from "../../components/ThemeControls";

const navigation = [
  { id: "overview", label: "Overview", href: "/workspace", group: "Workspace", icon: "▦" },
  { id: "projects", label: "Projects", href: "/workspace/projects", group: "Workspace", icon: "▤", badge: "8" },
  { id: "analytics", label: "Analytics", href: "/workspace/analytics", group: "Workspace", icon: "⌁" },
  { id: "team", label: "Team", href: "/workspace/team", group: "Manage", icon: "◉" },
  { id: "settings", label: "Settings", href: "/workspace/settings", group: "Manage", icon: "⚙" },
];

const sections: Record<string, { title: string; description: string; eyebrow: string; summary: string; details: string[] }> = {
  projects: { title: "Projects", description: "Track delivery, ownership and current project health.", eyebrow: "DELIVERY", summary: "Project workspace", details: ["Project records and ownership", "Status tracking and review queues", "Delivery milestones and dependencies"] },
  analytics: { title: "Analytics", description: "Understand performance and make decisions from evidence.", eyebrow: "INSIGHTS", summary: "Workspace analytics", details: ["Delivery trends and cycle time", "Quality and accessibility indicators", "Outcome metrics and reporting"] },
  team: { title: "Team", description: "Coordinate people, responsibilities and collaboration.", eyebrow: "PEOPLE", summary: "Team directory", details: ["Member roles and responsibilities", "Invitations and access reviews", "Activity and collaboration history"] },
  settings: { title: "Settings", description: "Configure workspace preferences and product behavior.", eyebrow: "CONFIGURATION", summary: "Workspace preferences", details: ["Appearance and accessibility preferences", "Workspace profile and notifications", "Security and data governance"] },
};

export async function generateStaticParams() {
  return Object.keys(sections).map((section) => ({ section }));
}

export async function generateMetadata({ params }: { params: Promise<{ section: string }> }): Promise<Metadata> {
  const { section } = await params;
  const data = sections[section];
  return { title: data?.title ?? "Workspace", description: data?.description ?? "Workspace section." };
}

export default async function WorkspaceSectionPage({ params }: { params: Promise<{ section: string }> }) {
  const { section } = await params;
  const data = sections[section];
  if (!data) notFound();
  const href = "/workspace/" + section;
  return (
    <AppShell
      brand={<Link className="udi-app-shell__wordmark" href="/workspace">UDI<span>.</span></Link>}
      workspaceName="Northstar Studio"
      navigation={navigation}
      activeHref={href}
      pageTitle={data.title}
      pageDescription={data.description}
      breadcrumbs={<Breadcrumbs items={[{ label: "Workspace", href: "/workspace" }, { label: data.title }]} />}
      headerActions={<><Link className="udi-app-shell__help-link" href="/contact">Help</Link><span className="udi-app-shell__avatar" aria-label="Signed in as PSP">PS</span></>}
      sidebarFooter={<div className="udi-app-shell__profile"><span className="udi-app-shell__avatar">PS</span><span><strong>PSP</strong><small>Workspace owner</small></span><span aria-hidden="true">···</span></div>}
    >
      <div className="udi-dashboard__section-placeholder">
        <Card>
          <p className="udi-app-shell__eyebrow">{data.eyebrow}</p>
          <h2>{data.summary}</h2>
          <p>This route is wired into the reusable shell. The section&apos;s production data contract and workflows are intentionally not fabricated.</p>
          <ul>{data.details.map((detail) => <li key={detail}>{detail}</li>)}</ul>
          {section === "settings" ? <><h3>Appearance</h3><ThemeControls /></> : null}
          <Badge variant="info">Starter pattern</Badge>
        </Card>
      </div>
    </AppShell>
  );
}
