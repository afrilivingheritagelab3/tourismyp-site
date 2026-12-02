import { getStore } from "@netlify/blobs";
import type { Config } from "@netlify/functions";
import { json } from "./_lib.mts";

// Public: list of dashboard-uploaded gallery items (newest first)
export default async () => {
  const meta = getStore({ name: "gallery-meta", consistency: "strong" });
  const { blobs } = await meta.list();
  const items = (await Promise.all(blobs.map((b) => meta.get(b.key, { type: "json" })))).filter(Boolean) as any[];
  items.sort((a, b) => (b.createdAt || 0) - (a.createdAt || 0));
  return json(items, 200, { "cache-control": "public, max-age=15" });
};

export const config: Config = { path: "/api/gallery", method: "GET" };
