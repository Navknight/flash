// HTTP side of the coach: tables, REST routes for the web page, and the MCP endpoint.
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StreamableHTTPServerTransport } from "@modelcontextprotocol/sdk/server/streamableHttp.js";
import type { FastifyInstance, FastifyRequest } from "fastify";
import { runAgent } from "./agent.ts";
import { pool, requireUser } from "./app.ts";
import { llmConfigured, span, type Embed, type Model } from "./llm.ts";
import { createLimiter } from "./raidLogic.ts";
import { addNote, tools } from "./tools.ts";

const DAILY_RUNS = 50; // per user, so one account cannot drain a free tier

export async function setupCoachTables() {
  await pool.query("create extension if not exists vector");
  await pool.query(`create table if not exists notes (
    id serial primary key,
    owner_uid text not null references users(uid),
    title text not null,
    created_at timestamptz not null default now()
  )`);
  // no vector index: each search scans one user's chunks, at most a few thousand rows
  await pool.query(`create table if not exists note_chunks (
    id serial primary key,
    note_id int not null references notes(id) on delete cascade,
    owner_uid text not null references users(uid),
    text text not null,
    tsv tsvector generated always as (to_tsvector('english', text)) stored,
    embedding vector
  )`);
  await pool.query("create index if not exists note_chunks_owner on note_chunks (owner_uid)");
  await pool.query(`create table if not exists coach_sessions (
    id serial primary key,
    uid text not null references users(uid),
    question text not null,
    answer text not null,
    tools jsonb not null,
    input_tokens int not null,
    output_tokens int not null,
    created_at timestamptz not null default now()
  )`);
  await pool.query("create index if not exists coach_sessions_uid on coach_sessions (uid, id)");
}

export function mcpServer(uid: string, embed?: Embed) {
  const server = new McpServer({ name: "flash-coach", version: "1.0.0" });
  for (const [name, tool] of Object.entries(tools)) {
    server.registerTool(
      name,
      {
        description: tool.description,
        inputSchema: tool.schema, // the SDK validates arguments against it
        annotations: { readOnlyHint: !tool.writes },
      },
      async (args: unknown) =>
        span(`tool.${name}`, { "mcp.tool": name }, async () => {
          try {
            const result = await tool.run(uid, args ?? {}, embed);
            return { content: [{ type: "text" as const, text: JSON.stringify(result) }] };
          } catch (err) {
            const message = (err as { statusCode?: number }).statusCode ? (err as Error).message : "The tool failed";
            return { content: [{ type: "text" as const, text: message }], isError: true };
          }
        }),
    );
  }
  return server;
}

type Deps = { auth?: typeof requireUser; model?: Model; embed?: Embed };

export function registerCoach(fastify: FastifyInstance, { auth = requireUser, model, embed }: Deps = {}) {
  const askLimit = createLimiter(5, 60_000);
  const noteLimit = createLimiter(10, 60_000);
  const mcpLimit = createLimiter(60, 60_000);
  const running = new Set<string>(); // one run per user, so the daily cap cannot be raced

  const user = async (request: FastifyRequest, limit?: (key: string) => boolean) => {
    const u = await auth(request);
    if (limit && !limit(u.uid))
      throw Object.assign(new Error("Too many requests. Wait a minute."), { statusCode: 429 });
    // notes and sessions reference users, and a client may get here before /api/me
    await pool.query("insert into users (uid, name, email) values ($1, $2, $3) on conflict (uid) do nothing", [
      u.uid,
      u.name ?? "anon",
      u.email ?? null,
    ]);
    return u.uid;
  };

  fastify.post<{ Body: { question: string; allowCreate?: boolean } }>(
    "/api/coach",
    {
      schema: {
        body: {
          type: "object",
          required: ["question"],
          properties: {
            question: { type: "string", minLength: 1, maxLength: 1000 },
            allowCreate: { type: "boolean" },
          },
        },
      },
    },
    async (request) => {
      const uid = await user(request, askLimit);
      if (!model && !llmConfigured())
        throw Object.assign(new Error("The coach is not set up on this server yet."), { statusCode: 503 });
      const {
        rows: [{ n }],
      } = await pool.query(
        "select count(*)::int as n from coach_sessions where uid = $1 and created_at > now() - interval '1 day'",
        [uid],
      );
      if (n >= DAILY_RUNS) throw Object.assign(new Error("Daily coach limit reached."), { statusCode: 429 });
      if (running.has(uid)) throw Object.assign(new Error("Your last question is still running."), { statusCode: 429 });
      running.add(uid);
      try {
        // name the fields: spreading the body would let a client send its own uid
        const { question, allowCreate } = request.body;
        return await runAgent({ uid, question, allowCreate, model, embed });
      } finally {
        running.delete(uid);
      }
    },
  );

  fastify.get("/api/coach/sessions", async (request) => {
    const uid = await user(request);
    const { rows } = await pool.query(
      "select id, question, answer, created_at from coach_sessions where uid = $1 order by id desc limit 10",
      [uid],
    );
    return rows;
  });

  fastify.get("/api/notes", async (request) => {
    const uid = await user(request);
    const { rows } = await pool.query(
      `select n.id, n.title, count(c.id)::int as chunks from notes n
         left join note_chunks c on c.note_id = n.id
        where n.owner_uid = $1 group by n.id order by n.id desc`,
      [uid],
    );
    return rows;
  });

  fastify.post<{ Body: { title: string; text: string } }>(
    "/api/notes",
    {
      schema: {
        body: {
          type: "object",
          required: ["title", "text"],
          properties: {
            title: { type: "string", minLength: 1, maxLength: 100 },
            text: { type: "string", minLength: 1, maxLength: 100_000 },
          },
        },
      },
    },
    async (request) => {
      const uid = await user(request, noteLimit);
      return addNote(uid, request.body.title, request.body.text, embed);
    },
  );

  fastify.delete<{ Params: { id: number } }>(
    "/api/notes/:id",
    { schema: { params: { type: "object", properties: { id: { type: "integer" } } } } },
    async (request, reply) => {
      const uid = await user(request);
      const { rowCount } = await pool.query("delete from notes where id = $1 and owner_uid = $2", [
        request.params.id,
        uid,
      ]);
      return reply.code(rowCount ? 204 : 404).send();
    },
  );

  // MCP over streamable HTTP, stateless: a new server per request, bound to the caller's login
  fastify.post("/api/mcp", async (request, reply) => {
    const uid = await user(request, mcpLimit);
    const server = mcpServer(uid, embed);
    const transport = new StreamableHTTPServerTransport({ sessionIdGenerator: undefined, enableJsonResponse: true });
    reply.hijack();
    reply.raw.on("close", () => server.close());
    try {
      await server.connect(transport);
      await transport.handleRequest(request.raw, reply.raw, request.body);
    } catch (err) {
      request.log.error(err); // Fastify no longer answers for a hijacked reply
      if (!reply.raw.headersSent) reply.raw.writeHead(500);
      reply.raw.end();
    }
  });
}
