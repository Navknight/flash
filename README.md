# Flash

[Why Lines of Code is a meaningless metric](https://desunit.com/blog/why-lines-of-code-are-a-meaningless-productivity-metric)

Flash is a fun way to learn. It builds on top of the idea of spaced repetition and allows students to learn through competition (friendly competition of course, totally friendly hehe).

There are 4 main features -

1. Battle rooms, where students can compete on different topics and even make their own battle rooms
2. DSA battles, cause why not
3. Boss raids, where a whole group fights one boss together
4. Leaderboard (_friendly_)

The Flash website is built using React with the backend running in fastify (to keep both components in a single language to reduce overhead). The backend is hosted on a single VM running Docker Compose.

Duel problems come from DeepMind CodeContests (Codeforces problems), licensed CC BY 4.0.

## Run locally

Needs Docker.

```
git clone https://github.com/Navknight/flash.git
cd flash
docker compose up --build
```

Open http://localhost and sign in with Google. Code duels need Piston, which only runs on Linux with cgroup v2. Install its runtimes once with `scripts/install-runtimes.sh`.

For live reload while coding:

```
docker build -t flash-db ./db
docker run -d -p 5432:5432 -e POSTGRES_USER=flash -e POSTGRES_PASSWORD=flash -e POSTGRES_DB=flash flash-db
echo "DATABASE_URL=postgres://flash:flash@localhost:5432/flash" > backend/.env
cd backend && npm install && npm run dev
cd frontend && npm install && npm run dev
```

Run the last two in separate terminals, then open http://localhost:5173.

## Study coach

An agent (`/coach`) that reads your history and notes and can make a practice deck. It needs an OpenAI-compatible model with tool calling. Put this in `/opt/flash/.env` on the server (or `.env` next to `docker-compose.yml`, and `backend/.env` for `npm run dev`):

```
LLM_BASE_URL=https://api.cloudflare.com/client/v4/accounts/<account id>/ai/v1
LLM_API_KEY=<token>
LLM_MODEL=@cf/meta/llama-3.3-70b-instruct-fp8-fast
EMBED_MODEL=@cf/baai/bge-base-en-v1.5   # optional; without it, note search is keyword only
```

Without `LLM_MODEL` the rest of the site works and the coach says it is not set up.

The same tools are served over MCP (streamable HTTP) at `/api/mcp`; send a Firebase ID token as `Authorization: Bearer <token>` (tokens expire after an hour).

Traces go to the backend log; set `OTEL_TRACES_EXPORTER=otlp` and `OTEL_EXPORTER_OTLP_ENDPOINT` to send them to a collector.

```
cd backend
DATABASE_URL=postgres://flash:flash@localhost:5432/flash npm test   # without DATABASE_URL the database tests are skipped
DATABASE_URL=... LLM_BASE_URL=... LLM_MODEL=... npm run eval        # 20 fixed cases against a real model
```

## Code

- `backend/server.ts`: starts the server, checks logins, creates tables, plugs in each game mode
- `backend/app.ts`: REST API and database connection
- `backend/quiz.ts`: quiz races
- `backend/duels.ts`: code duels, matchmaking and Elo
- `backend/raids.ts`, `raidLogic.ts`: boss raids and their rules
- `backend/coach.ts`, `agent.ts`, `tools.ts`, `llm.ts`: study coach routes and MCP, agent loop, tools and note search, model client
- `db/Dockerfile`: Postgres 16 with pgvector
- `backend/problems.json`: duel problems and tests
- `frontend/src/`: one file per page (`Home`, `Upload`, `Room`, `Duels`, `Leaderboard`, `Profile`, `BossRaid`, `Coach`), shared bits in `components/` and `lib/`
- `frontend/Caddyfile`: serves the site, sends `/api` and `/socket.io` to the backend
- `.github/workflows/deploy.yml`: deploys to the VM over SSH on every push to `main`
- `scripts/install-runtimes.sh`: installs the Piston language runtimes (once per server)
- `scripts/import-problems.ts`: builds `problems.json`
- `test/decks/`: sample decks for testing upload
