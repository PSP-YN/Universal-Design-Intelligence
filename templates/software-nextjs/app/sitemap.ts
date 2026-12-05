import type { MetadataRoute } from "next";
export default function sitemap(): MetadataRoute.Sitemap {
  const base = process.env.NEXT_PUBLIC_SITE_URL ?? "https://example.com";
  return [
    { url: base, changeFrequency: "monthly", priority: 1 },
    { url: `${base}/contact`, changeFrequency: "yearly", priority: 0.4 },
    { url: `${base}/workspace`, changeFrequency: "weekly", priority: 0.7 },
    { url: `${base}/templates/hackathon`, changeFrequency: "monthly", priority: 0.7 },
    { url: `${base}/resources`, changeFrequency: "monthly", priority: 0.8 },
    { url: `${base}/templates/public-service`, changeFrequency: "monthly", priority: 0.8 },
  ];
}
