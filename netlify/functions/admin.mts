import { getStore } from "@netlify/blobs";
import type { Config, Context } from "@netlify/functions";
import { CATEGORIES, cookieHeader, isAuthed, json, makeToken, passwordOk } from "./_lib.mts";

const ALLOWED = ["image/jpeg", "image/png", "image/webp"];
const MAX_BYTES = 4 * 1024 * 1024; // function payload limit is ~4.5 MB; the dashboard shrinks photos first

function youtubeId(url: string): string | null {
  const m = url.match(/(?:youtu\.be\/|youtube\.com\/(?:watch\?v=|embed\/|shorts\/))([\w-]{11})/);
  return m ? m[1] : null;
}

export default async (req: Request, context: Context) => {
  const action = context.params.action;
  const meta = getStore({ name: "gallery-meta", consistency: "strong" });
  const files = getStore({ name: "gallery-files", consistency: "strong" });

  if (action === "login" && req.method === "POST") {
    const { password } = await req.json().catch(() => ({ password: "" }));
    if (!passwordOk(String(password || ""))) {
      await new Promise((r) => setTimeout(r, 600));
      return json({ error: "Wrong password" }, 401);
    }
    return json({ ok: true }, 200, { "set-cookie": cookieHeader(makeToken()) });
  }
  if (action === "logout") return json({ ok: true }, 200, { "set-cookie": cookieHeader("", true) });
  if (action === "session") return json({ authed: isAuthed(req) });

  if (!isAuthed(req)) return json({ error: "Please sign in" }, 401);

  if (action === "list" && req.method === "GET") {
    const { blobs } = await meta.list();
    const items = (await Promise.all(blobs.map((b) => meta.get(b.key, { type: "json" })))).filter(Boolean) as any[];
    items.sort((a, b) => (b.createdAt || 0) - (a.createdAt || 0));
    return json({ items, categories: CATEGORIES });
  }

  if (action === "upload" && req.method === "POST") {
    const form = await req.formData();
    const category = CATEGORIES.includes(String(form.get("category"))) ? String(form.get("category")) : "Other";
    const caption = String(form.get("caption") || "").slice(0, 160);
    const sensitive = form.get("sensitive") === "true";
    const featured = form.get("featured") === "true";
    const id = crypto.randomUUID();
    const video = String(form.get("video") || "").trim();

    if (video) {
      const yt = youtubeId(video);
      if (!yt) return json({ error: "Only YouTube links are supported for video" }, 400);
      const item = { id, type: "video", youtube: yt, category, caption, sensitive, featured: false, createdAt: Date.now() };
      await meta.setJSON(id, item);
      return json(item, 201);
    }
    const file = form.get("file");
    if (!(file instanceof File)) return json({ error: "No file" }, 400);
    if (!ALLOWED.includes(file.type)) return json({ error: "Use a JPG, PNG or WebP image" }, 400);
    if (file.size > MAX_BYTES) return json({ error: "Image is too large (max 4 MB)" }, 413);
    await files.set(id, await file.arrayBuffer(), { metadata: { type: file.type } });
    const item = { id, type: "image", src: `/api/media/${id}`, category, caption, sensitive, featured, createdAt: Date.now() };
    await meta.setJSON(id, item);
    return json(item, 201);
  }

  const id = context.params.id;
  if (!id || !/^[a-z0-9-]{8,64}$/i.test(id)) return json({ error: "Bad id" }, 400);

  if (action === "item" && req.method === "PATCH") {
    const cur = (await meta.get(id, { type: "json" })) as any;
    if (!cur) return json({ error: "Not found" }, 404);
    const b = await req.json().catch(() => ({}));
    if (typeof b.caption === "string") cur.caption = b.caption.slice(0, 160);
    if (CATEGORIES.includes(b.category)) cur.category = b.category;
    if (typeof b.sensitive === "boolean") cur.sensitive = b.sensitive;
    if (typeof b.featured === "boolean") cur.featured = b.featured;
    await meta.setJSON(id, cur);
    return json(cur);
  }
  if (action === "item" && req.method === "DELETE") {
    await meta.delete(id);
    await files.delete(id);
    return json({ ok: true });
  }
  return json({ error: "Not found" }, 404);
};

export const config: Config = { path: ["/api/admin/:action", "/api/admin/:action/:id"] };
