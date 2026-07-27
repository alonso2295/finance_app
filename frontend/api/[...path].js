// Same-origin proxy to the backend API.
//
// The browser only ever talks to this Vercel domain (/api/*), which makes the
// session cookie first-party from the browser's point of view. Without this,
// Safari/iOS blocks the HttpOnly auth cookie entirely because the frontend
// (vercel.app) and backend (onrender.com) are different sites — SameSite=None
// does not override Safari's full third-party cookie blocking.
//
// BACKEND_URL is read at request time from Vercel's environment variables, so
// the backend URL can change without touching this file.
//
// Note: req.query.path (the Next.js-style catch-all convention) is not
// populated for plain Vercel Functions outside a Next.js project, so the
// target path is derived from req.url directly instead.
export default async function handler(req, res) {
  const backendUrl = process.env.BACKEND_URL;
  if (!backendUrl) {
    res.status(500).json({ detail: 'BACKEND_URL no está configurada en Vercel.' });
    return;
  }

  const url = new URL(req.url, 'http://internal');
  const pathAndQuery = url.pathname.replace(/^\/api\/?/, '') + url.search;
  const targetUrl = `${backendUrl.replace(/\/$/, '')}/${pathAndQuery}`;

  const headers = { ...req.headers };
  delete headers.host;
  delete headers.connection;
  delete headers['content-length'];
  delete headers['transfer-encoding'];
  delete headers['accept-encoding'];

  const hasBody = !['GET', 'HEAD'].includes(req.method);

  try {
    const response = await fetch(targetUrl, {
      method: req.method,
      headers,
      body: hasBody && req.body ? JSON.stringify(req.body) : undefined,
    });

    const setCookie = response.headers.get('set-cookie');
    if (setCookie) res.setHeader('Set-Cookie', setCookie);

    const contentType = response.headers.get('content-type');
    if (contentType) res.setHeader('Content-Type', contentType);

    res.status(response.status);
    const buffer = await response.arrayBuffer();
    res.send(Buffer.from(buffer));
  } catch (error) {
    console.error('Proxy error calling', targetUrl, error);
    res.status(502).json({
      detail: 'No fue posible contactar al servidor. Intenta nuevamente en unos segundos.',
      debug: String(error && error.message ? error.message : error),
    });
  }
}
