// Shared by coach.test.ts and evals.ts: build the schema and seed a student with history.
import { spawn } from "node:child_process";
import { setTimeout as sleep } from "node:timers/promises";
import { pool } from "./app.ts";

// Booting the real server runs the real schema setup, so this also checks it on a used database.
export async function setupSchema() {
  const port = String(30_000 + Math.floor(Math.random() * 10_000));
  const server = spawn(process.execPath, ["server.ts"], {
    cwd: import.meta.dirname,
    env: { ...process.env, PORT: port },
    stdio: "ignore",
  });
  try {
    for (let i = 0; i < 100 && server.exitCode === null; i++) {
      const res = await fetch(`http://127.0.0.1:${port}/api/health`).catch(() => null);
      if (res?.ok) return;
      await sleep(100);
    }
    throw new Error("server did not start; check DATABASE_URL and pgvector");
  } finally {
    server.kill();
  }
}

export async function seedStudent(uid: string) {
  await pool.query("insert into users (uid, name) values ($1, 'Test Student') on conflict do nothing", [uid]);
  for (const [subject, correct] of [["Operating Systems", 3], ["Computer Networks", 9]] as const) {
    const {
      rows: [{ id }],
    } = await pool.query("insert into decks (owner_uid, title, subject) values ($1, $2, $3) returning id", [
      uid,
      `${subject} basics`,
      subject,
    ]);
    await pool.query("insert into cards (deck_id, prompt, answer) values ($1, $2, 'yes')", [
      id,
      subject === "Operating Systems" ? "What causes a deadlock?" : "What does TCP guarantee?",
    ]);
    await pool.query("insert into race_results (deck_id, uid, score, correct, total) values ($1, $2, 0, $3, 10)", [
      id,
      uid,
      correct,
    ]);
  }
}

export async function removeStudents(prefix: string) {
  const like = `${prefix}%`;
  await pool.query("delete from coach_sessions where uid like $1", [like]);
  await pool.query("delete from notes where owner_uid like $1", [like]);
  await pool.query("delete from race_results where uid like $1", [like]);
  await pool.query("delete from decks where owner_uid like $1", [like]);
  await pool.query("delete from users where uid like $1", [like]);
}
