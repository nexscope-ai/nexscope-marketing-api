import { readFileSync } from 'node:fs';

const [slug, flag, ...extra] = process.argv.slice(2);
const read = path => JSON.parse(readFileSync(new URL(path, import.meta.url), 'utf8'));
const bodies = read('../requests.json');
if (!Object.hasOwn(bodies, slug) || extra.length || (flag !== undefined && flag !== '--send')) {
  console.error('Usage: node examples/javascript/run.mjs SLUG [--send]');
  process.exit(1);
}
const path = read('../../catalog.json').operations[slug].path;
if (!path.startsWith('/') || /[\r\n?#]/.test(path)) throw new Error('Invalid endpoint path');
const url = 'https://api.nexscope.ai' + path;
const body = bodies[slug];
if (!flag) {
  console.log(JSON.stringify({url, body}, null, 2));
  process.exit(0);
}
const key = process.env.NEXSCOPE_API_KEY?.trim();
if (!key) {
  console.error('Set NEXSCOPE_API_KEY before sending.');
  process.exit(1);
}
try {
  const res = await fetch(url, {
    method: 'POST', redirect: 'error', signal: AbortSignal.timeout(60000),
    headers: {'Content-Type': 'application/json', Authorization: 'Bearer ' + key},
    body: JSON.stringify(body)
  });
  if (!res.ok) {
    console.error('HTTP ' + res.status + '. Check your request and account before retrying.');
    process.exit(1);
  }
  const data = await res.json();
  console.log(JSON.stringify(data, null, 2));
  if ((data?.code ?? 0) !== 0) process.exitCode = 1;
} catch {
  console.error('No valid JSON response. Check usage before retrying.');
  process.exitCode = 1;
}
