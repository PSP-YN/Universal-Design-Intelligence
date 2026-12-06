import type { MetadataRoute } from "next";
export default function sitemap(): MetadataRoute.Sitemap {
  const base = process.env.NEXT_PUBLIC_SITE_URL ?? "https://example.com";
  return [
    { url: base, changeFrequency: "monthly", priority: 1 },
    { url: `${base}/contact`, changeFrequency: "yearly", priority: 0.4 },
    { url: `${base}/workspace`, changeFrequency: "weekly", priority: 0.7 },
    { url: `${base}/templates/hackathon`, changeFrequency: "monthly", priority: 0.7 },
    { url: `${base}/templates/academic`, changeFrequency: "monthly", priority: 0.7 },
    { url: `${base}/resources`, changeFrequency: "monthly", priority: 0.8 },
    { url: `${base}/docs`, changeFrequency: "monthly", priority: 0.9 },
    ...["getting-started", "design-workflow", "research-library", "react-library", "tokens-figma", "quality-benchmarks"].map((slug) => ({
      url: `${base}/docs/${slug}`, changeFrequency: "monthly" as const, priority: 0.7,
    })),
  ];
}
