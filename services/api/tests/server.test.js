import test from 'node:test';
import assert from 'node:assert/strict';

import { buildServer } from '../src/server.js';

test('GET /health returns ok', async () => {
  const app = buildServer();
  const res = await app.inject({ method: 'GET', url: '/health' });
  assert.equal(res.statusCode, 200);
  const body = res.json();
  assert.equal(body.success, true);
  await app.close();
});

test('POST /api/v1/nlp/parse proxies AI response', async () => {
  global.fetch = async () => ({
    ok: true,
    async json() {
      return { success: true, data: [{ action: 'click', target: 'button', text: 'Login' }] };
    },
  });

  const app = buildServer();
  const res = await app.inject({
    method: 'POST',
    url: '/api/v1/nlp/parse',
    payload: { text: 'klik tombol "Login"', language: 'id' },
  });

  assert.equal(res.statusCode, 200);
  const body = res.json();
  assert.equal(body.success, true);
  assert.equal(body.data[0].action, 'click');
  await app.close();
});
