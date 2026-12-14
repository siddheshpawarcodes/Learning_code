#!/usr/bin/env node
// Tiny local web server for previewing the course site. No dependencies.
// Usage: node scripts/serve.js [port]      (default port 8000)
// Unlike `python3 -m http.server`, it sends "Cache-Control: no-store", so the browser never
// shows a stale copy of the site's CSS or JavaScript after the files change.
'use strict';

const http = require('node:http');
const fs = require('node:fs');
const path = require('node:path');

const root = path.resolve(__dirname, '..');
// Machine-local settings (git-ignored). Optional: a missing file is fine.
try {
  process.loadEnvFile(path.join(root, '.env.local'));
} catch (e) {
  if (e.code !== 'ENOENT') throw e;
}
const port = Number(process.argv[2]) || Number(process.env.PORT) || 8000;
const types = {
  '.html': 'text/html; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.mjs': 'text/javascript; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.md': 'text/markdown; charset=utf-8',
  '.svg': 'image/svg+xml',
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.ico': 'image/x-icon',
};

const server = http.createServer((req, res) => {
  let rel;
  try {
    rel = decodeURIComponent(new URL(req.url, 'http://localhost').pathname);
  } catch (e) {
    res.writeHead(400).end('Bad request');
    return;
  }
  let file = path.join(root, rel);
  if (file !== root && !file.startsWith(root + path.sep)) {
    res.writeHead(403).end('Forbidden');
    return;
  }
  // Never serve dotfiles (.env.local holds secrets) or anything inside dot folders (.git, ...).
  if (path.relative(root, file).split(path.sep).some((part) => part.startsWith('.'))) {
    res.writeHead(404, { 'Cache-Control': 'no-store' }).end('Not found');
    return;
  }
  if (fs.existsSync(file) && fs.statSync(file).isDirectory()) file = path.join(file, 'index.html');
  fs.readFile(file, (err, data) => {
    if (err) {
      res.writeHead(404, { 'Cache-Control': 'no-store' }).end('Not found');
      return;
    }
    res.writeHead(200, {
      'Content-Type': types[path.extname(file).toLowerCase()] || 'application/octet-stream',
      'Cache-Control': 'no-store',
    });
    res.end(data);
  });
});

server.on('error', (e) => {
  console.error(e.code === 'EADDRINUSE' ? 'Port ' + port + ' is already in use. Try: node scripts/serve.js ' + (port + 1) : e.message);
  process.exit(1);
});
server.listen(port, () => console.log('Course site: http://localhost:' + port + '/   (Ctrl+C to stop)'));
