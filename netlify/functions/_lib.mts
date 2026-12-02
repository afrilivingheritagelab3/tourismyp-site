import { createHmac, timingSafeEqual } from "node:crypto";

export const CATEGORIES = ["Cultural Games", "Trail Mechanics", "Knots", "Wild Kitchen", "Cohort", "Other"];
const COOKIE = "typ_admin";
const TTL_MS = 1000 * 60 * 60 * 8;

function secret(): string {
  return Netlify.env.get("ADMIN_PASSWORD") || "";
}
function sign(payload: string): string {
  return createHmac("sha256", secret() + "|tourismyp").update(payload).digest("hex");
}
export function passwordOk(input: string): boolean {
  const s = secret();
  if (!s) return false;
  const a = Buffer.from(input), b = Buffer.from(s);
  return a.length === b.length && timingSafeEqual(a, b);
}
export function makeToken(): string {
  const exp = String(Date.now() + TTL_MS);
  return `${exp}.${sign(exp)}`;
}
export function isAuthed(req: Request): boolean {
  if (!secret()) return false;
  const m = (req.headers.get("cookie") || "").match(new RegExp(`${COOKIE}=([^;]+)`));
  if (!m) return false;
  const [exp, sig] = decodeURIComponent(m[1]).split(".");
  if (!exp || !sig || Number(exp) < Date.now()) return false;
  const good = sign(exp);
  return sig.length === good.length && timingSafeEqual(Buffer.from(sig), Buffer.from(good));
}
export function cookieHeader(token: string, clear = false): string {
  const base = `${COOKIE}=${clear ? "" : encodeURIComponent(token)}; Path=/; HttpOnly; Secure; SameSite=Strict`;
  return clear ? `${base}; Max-Age=0` : `${base}; Max-Age=${TTL_MS / 1000}`;
}
export const json = (data: unknown, status = 200, extra: Record<string, string> = {}) =>
  new Response(JSON.stringify(data), { status, headers: { "content-type": "application/json", "cache-control": "no-store", ...extra } });
