import Fastify from 'fastify';

export function buildServer() {
  const app = Fastify({ logger: true });

  app.get('/health', async () => ({
    success: true,
    data: { service: 'api', status: 'ok' },
  }));

  app.post('/api/v1/nlp/parse', async (request, reply) => {
    try {
      const payload = request.body ?? {};
      const aiBaseUrl = process.env.AI_SERVICE_URL ?? 'http://localhost:5000';

      const response = await fetch(`${aiBaseUrl}/api/v1/nlp/parse`, {
        method: 'POST',
        headers: { 'content-type': 'application/json' },
        body: JSON.stringify(payload),
      });

      if (!response.ok) {
        return reply.status(502).send({
          success: false,
          error: { code: 'AI_SERVICE_ERROR', message: 'Failed to parse command in AI service' },
        });
      }

      const data = await response.json();
      return { success: true, data: data.data };
    } catch (err) {
      return reply.status(500).send({
        success: false,
        error: { code: 'INTERNAL_ERROR', message: err.message },
      });
    }
  });

  return app;
}

if (process.env.NODE_ENV !== 'test') {
  const app = buildServer();
  const port = Number(process.env.PORT ?? 4000);
  app.listen({ port, host: '0.0.0.0' }).catch((err) => {
    app.log.error(err);
    process.exit(1);
  });
}
