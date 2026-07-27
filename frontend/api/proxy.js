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
// The route is a single, non-dynamic function (see vercel.json): a catch-all
// filename like [...path].js only matches a single path segment for plain
// (non-Next.js) Vercel projects, so nested paths like /api/auth/signup would
// 404 before ever reaching this code. The vercel.json rewrite instead sends
// every /api/* request here with the original path in the `path` query param.
export default async function handler(req, res) {
  const backendUrl = process.env.BACKEND_URL;
  if (!backendUrl) {
    res.status(500).json({ detail: 'BACKEND_URL no está configurada en Vercel.' });
    return;
  }

  const { path, ...query } = req.query;
  const pathSegments = Array.isArray(path) ? path.join('/') : path || '';
  const queryString = new URLSearchParams(query).toString();
  const targetUrl = `${backendUrl.replace(/\/$/, '')}/${pathSegments}${queryString ? `?${queryString}` : ''}`;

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
