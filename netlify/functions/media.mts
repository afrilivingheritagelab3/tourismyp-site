import { getStore } from "@netlify/blobs";
import type { Config, Context } from "@netlify/functions";

// Public: serves an uploaded image by id
export default async (_req: Request, context: Context) => {
  const id = context.params.id;
  if (!id || !/^[a-z0-9-]{8,64}$/i.test(id)) return new Response("Not found", { status: 404 });
  const files = getStore({ name: "gallery-files", consistency: "strong" });
  const entry = await files.getWithMetadata(id, { type: "arrayBuffer" });
  if (!entry) return new Response("Not found", { status: 404 });
  return new Response(entry.data, {
    headers: { "content-type": String(entry.metadata?.type || "image/jpeg"), "cache-control": "public, max-age=31536000, immutable" },
  });
};

export const config: Config = { path: "/api/media/:id", method: "GET" };
