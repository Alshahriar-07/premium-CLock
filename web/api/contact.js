// POST /api/contact
// Server-side proxy for Web3Forms so the access key never reaches the browser.
// Set FORMKEY in the Vercel project's Environment Variables (and in .env locally).

const WEB3FORMS_ENDPOINT = "https://api.web3forms.com/submit";
const LIMITS = { name: 100, email: 254, subject: 150, message: 5000 };
const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;

function send(res, statusCode, payload) {
  res.statusCode = statusCode;
  res.setHeader("Content-Type", "application/json; charset=utf-8");
  res.setHeader("Cache-Control", "no-store");
  res.end(JSON.stringify(payload));
}

async function readJsonBody(req) {
  if (req.body && typeof req.body === "object") {
    if (Buffer.isBuffer(req.body)) {
      try { return JSON.parse(req.body.toString("utf8")); } catch { return null; }
    }
    return req.body;
  }
  if (typeof req.body === "string") {
    try { return JSON.parse(req.body); } catch { return null; }
  }
  let raw = "";
  for await (const chunk of req) raw += chunk;
  if (!raw) return {};
  try { return JSON.parse(raw); } catch { return null; }
}

module.exports = async function handler(req, res) {
  if (req.method !== "POST") {
    res.setHeader("Allow", "POST");
    return send(res, 405, { ok: false, error: "Method not allowed." });
  }

  const body = await readJsonBody(req);
  if (!body || typeof body !== "object") {
    return send(res, 400, { ok: false, error: "Invalid request body." });
  }

  const name = String(body.name ?? "").trim();
  const email = String(body.email ?? "").trim();
  const subject = String(body.subject ?? "").trim();
  const message = String(body.message ?? "").trim();

  if (!name || !email || !subject || !message) {
    return send(res, 400, { ok: false, error: "Please fill in every field." });
  }
  if (
    name.length > LIMITS.name ||
    email.length > LIMITS.email ||
    subject.length > LIMITS.subject ||
    message.length > LIMITS.message
  ) {
    return send(res, 400, { ok: false, error: "One of the fields is too long." });
  }
  if (!EMAIL_RE.test(email)) {
    return send(res, 400, { ok: false, error: "Please enter a valid email address." });
  }

  const accessKey = (process.env.FORMKEY || "").trim();
  if (!accessKey) {
    console.error("Contact form: FORMKEY environment variable is not set.");
    return send(res, 500, { ok: false, error: "The contact form is not configured yet. Please try again later." });
  }

  try {
    const response = await fetch(WEB3FORMS_ENDPOINT, {
      method: "POST",
      headers: { "Content-Type": "application/json", Accept: "application/json" },
      body: JSON.stringify({
        access_key: accessKey,
        name,
        email,
        subject,
        message,
      }),
    });

    let data = null;
    try { data = await response.json(); } catch {}

    if (response.ok && data && data.success) {
      return send(res, 200, { ok: true });
    }

    console.error("Contact form: Web3Forms rejected the submission.", response.status, data && data.message);
    return send(res, 502, { ok: false, error: "Could not send your message. Please try again." });
  } catch (error) {
    console.error("Contact form: Web3Forms request failed.", error && error.message);
    return send(res, 502, { ok: false, error: "Could not reach the mail service. Please try again." });
  }
};
