"use client";

import Link from "next/link";
import { AppShell, Badge, Breadcrumbs, Card, DataTable } from "@udi/react";

const navigation = [
  { id: "overview", label: "Overview", href: "/workspace", group: "Workspace", icon: "▦" },
  { id: "projects", label: "Projects", href: "/workspace/projects", group: "Workspace", icon: "▤", badge: "8" },
  { id: "analytics", label: "Analytics", href: "/workspace/analytics", group: "Workspace", icon: "⌁" },
  { id: "team", label: "Team", href: "/workspace/team", group: "Manage", icon: "◉" },
  { id: "settings", label: "Settings", href: "/workspace/settings", group: "Manage", icon: "⚙" },
];

const projects = [
  { id: "UDI-104", name: "Customer portal redesign", owner: "A. Rao", status: "In review", updated: "Today" },
  { id: "UDI-103", name: "Accessibility audit", owner: "M. Iyer", status: "In progress", updated: "Yesterday" },
  { id: "UDI-102", name: "Billing experience", owner: "P. Shah", status: "At risk", updated: "Dec 2" },
  { id: "UDI-101", name: "Design token migration", owner: "S. Kumar", status: "Complete", updated: "Dec 1" },
];

const activity = [
  { initials: "AR", title: "Ananya Rao", action: "submitted the customer portal for review", time: "18 minutes ago" },
  { initials: "MI", title: "Meera Iyer", action: "completed the keyboard audit", time: "1 hour ago" },
  { initials: "PS", title: "Priya Shah", action: "flagged a billing dependency", time: "3 hours ago" },
];

function statusVariant(status: string): "success" | "warning" | "info" | "neutral" {
  if (status === "Complete") return "success";
  if (status === "At risk") return "warning";
  if (status === "In review") return "info";
  return "neutral";
}

export function WorkspaceDashboard() {
  return (
    <AppShell
      brand={<Link className="udi-app-shell__wordmark" href="/workspace">UDI<span>.</span></Link>}
      workspaceName="Northstar Studio"
      navigation={navigation}
      activeHref="/workspace"
      pageTitle="Workspace overview"
      pageDescription="A clear view of the work, decisions and delivery risks across your team."
      breadcrumbs={<Breadcrumbs items={[{ label: "Workspace", href: "/workspace" }, { label: "Overview" }]} />}
      headerActions={<><Link className="udi-app-shell__help-link" href="/contact">Help</Link><span className="udi-app-shell__avatar" aria-label="Signed in as PSP">PS</span></>}
      sidebarFooter={<div className="udi-app-shell__profile"><span className="udi-app-shell__avatar">PS</span><span><strong>PSP</strong><small>Workspace owner</small></span><span aria-hidden="true">···</span></div>}
    >
      <section className="udi-dashboard__metrics" aria-label="Workspace metrics">
        <Card className="udi-dashboard__metric"><span className="udi-dashboard__metric-label">Active projects</span><strong>08</strong><span className="udi-dashboard__metric-note"><Badge variant="success">+2</Badge> from last month</span></Card>
        <Card className="udi-dashboard__metric"><span className="udi-dashboard__metric-label">Tasks completed</span><strong>124</strong><span className="udi-dashboard__metric-note"><Badge variant="success">+12%</Badge> this month</span></Card>
        <Card className="udi-dashboard__metric"><span className="udi-dashboard__metric-label">Awaiting review</span><strong>06</strong><span className="udi-dashboard__metric-note"><Badge variant="warning">Needs attention</Badge> across 3 projects</span></Card>
        <Card className="udi-dashboard__metric"><span className="udi-dashboard__metric-label">On-time delivery</span><strong>94.2%</strong><span className="udi-dashboard__metric-note"><Badge variant="success">+3.4%</Badge> against target</span></Card>
      </section>

      <section className="udi-dashboard__primary-grid">
        <Card className="udi-dashboard__projects">
          <div className="udi-dashboard__section-head"><div><p className="udi-app-shell__eyebrow">DELIVERY</p><h2>Projects requiring attention</h2><p>Recent work across your workspace</p></div><Link href="/workspace/projects" className="udi-dashboard__text-link">View all projects <span aria-hidden="true">→</span></Link></div>
          <DataTable caption="Current project status" rows={projects} getRowKey={(row) => row.id} columns={[
            { key: "name", header: "Project", sortable: true, render: (row) => <span className="udi-dashboard__project-name"><strong>{row.name}</strong><small>{row.id}</small></span> },
            { key: "owner", header: "Owner", render: (row) => row.owner },
            { key: "status", header: "Status", render: (row) => <Badge variant={statusVariant(row.status)}>{row.status}</Badge> },
            { key: "updated", header: "Updated", render: (row) => row.updated },
          ]} initialPageSize={4} pageSizeOptions={[4, 8]} />
        </Card>

        <Card className="udi-dashboard__activity">
          <div className="udi-dashboard__section-head"><div><p className="udi-app-shell__eyebrow">TEAM</p><h2>Recent activity</h2><p>Latest updates from your team</p></div></div>
          <ol className="udi-dashboard__activity-list">
            {activity.map((item) => <li key={item.initials + item.time}><span className="udi-dashboard__activity-avatar">{item.initials}</span><div><p><strong>{item.title}</strong> {item.action}</p><small>{item.time}</small></div></li>)}
          </ol>
          <Link href="/workspace/team" className="udi-dashboard__text-link">View team activity <span aria-hidden="true">→</span></Link>
        </Card>
      </section>

      <section className="udi-dashboard__bottom-grid">
        <Card><div className="udi-dashboard__section-head"><div><p className="udi-app-shell__eyebrow">PRIORITIES</p><h2>This week</h2><p>Focus areas for the next five days</p></div></div><ul className="udi-dashboard__priority-list"><li><span className="udi-dashboard__priority-dot udi-dashboard__priority-dot--warning" /><span><strong>Resolve billing dependency</strong><small>Billing experience · Due today</small></span><Badge variant="warning">High</Badge></li><li><span className="udi-dashboard__priority-dot udi-dashboard__priority-dot--info" /><span><strong>Review portal accessibility</strong><small>Customer portal · Due tomorrow</small></span><Badge variant="info">Review</Badge></li><li><span className="udi-dashboard__priority-dot udi-dashboard__priority-dot--success" /><span><strong>Approve token migration</strong><small>Design system · Due Friday</small></span><Badge variant="success">Ready</Badge></li></ul></Card>
        <Card className="udi-dashboard__quick-action"><p className="udi-app-shell__eyebrow">GET STARTED</p><h2>Keep the work moving.</h2><p>Create a project, invite a teammate or inspect the design system components.</p><div className="udi-cluster"><Link className="udi-button udi-button--primary" href="/components">Explore components</Link><Link className="udi-button udi-button--secondary" href="https://github.com/PSP-YN/Universal-Design-Intelligence">View source</Link></div></Card>
      </section>
      <p className="udi-dashboard__disclaimer">Demonstration workspace. Metrics, people and project records are sample data, not live business information.</p>
    </AppShell>
  );
}
