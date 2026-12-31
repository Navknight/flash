import { useCallback, useEffect, useState, type ChangeEvent, type FormEvent } from "react";
import { Link } from "react-router";
import { useUser } from "./firebase";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import Panel from "@/components/Panel";

type Result = {
  answer: string;
  steps: { tool: string; ok: boolean }[];
  deckId?: number;
  inputTokens: number;
  outputTokens: number;
};
type Note = { id: number; title: string; chunks: number };
type Session = { id: number; question: string; answer: string };

const area =
  "w-full rounded-md border border-input bg-transparent px-3 py-2 text-sm outline-none focus-visible:ring-3 focus-visible:ring-ring/50";

export default function Coach() {
  const user = useUser();
  const [notes, setNotes] = useState<Note[]>([]);
  const [sessions, setSessions] = useState<Session[]>([]);
  const [result, setResult] = useState<Result | null>(null);
  const [noteText, setNoteText] = useState("");
  const [noteTitle, setNoteTitle] = useState("");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");

  const api = useCallback(
    async (path: string, method = "GET", body?: object) => {
      const res = await fetch(path, {
        method,
        headers: {
          Authorization: `Bearer ${await user!.getIdToken()}`,
          ...(body && { "Content-Type": "application/json" }),
        },
        body: body && JSON.stringify(body),
      });
      if (res.status === 204) return null;
      const data = await res.json().catch(() => null);
      if (!res.ok) throw new Error(data?.message ?? "Something went wrong. Try again.");
      return data;
    },
    [user],
  );

  const load = useCallback(async () => {
    const [n, s] = await Promise.all([api("/api/notes"), api("/api/coach/sessions")]);
    setNotes(n);
    setSessions(s);
  }, [api]);

  useEffect(() => {
    if (user) Promise.resolve().then(load).catch((e) => setError(e.message));
  }, [user, load]);

  const run = async (action: () => Promise<unknown>) => {
    setBusy(true);
    setError("");
    try {
      await action();
      await load();
    } catch (e) {
      setError((e as Error).message);
    } finally {
      setBusy(false);
    }
  };

  const ask = (e: FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    const form = new FormData(e.currentTarget);
    setResult(null);
    run(async () =>
      setResult(
        await api("/api/coach", "POST", {
          question: form.get("question"),
          allowCreate: form.has("allowCreate"),
        }),
      ),
    );
  };

  const onFile = async (e: ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;
    if (file.size > 100_000) return setError("Notes can be at most 100 KB.");
    setNoteTitle((t) => t || file.name.slice(0, 100));
    setNoteText(await file.text());
  };

  const addNote = (e: FormEvent) => {
    e.preventDefault();
    run(async () => {
      await api("/api/notes", "POST", { title: noteTitle, text: noteText });
      setNoteTitle("");
      setNoteText("");
    });
  };

  if (!user)
    return <p className="mt-10 text-center text-muted-foreground">Sign in to use the study coach.</p>;

  return (
    <div className="mx-auto mt-10 flex max-w-3xl flex-col gap-5 px-4 pb-16">
      <h1 className="text-4xl font-extrabold">Study coach</h1>

      <Panel title="Ask">
        <form onSubmit={ask} className="flex flex-col gap-3">
          <textarea
            name="question"
            aria-label="Your question"
            placeholder="e.g. What should I revise? What do my notes say about deadlocks?"
            maxLength={1000}
            rows={3}
            required
            className={area}
          />
          <label className="flex items-center gap-2 text-sm">
            <input type="checkbox" name="allowCreate" />
            Let the coach create a practice deck (decks are visible to everyone)
          </label>
          <Button type="submit" className="self-start" disabled={busy}>
            {busy ? "Working..." : "Ask"}
          </Button>
        </form>
        <div aria-live="polite">
          {result && (
            <div className="mt-4 border-t pt-4">
              <p className="whitespace-pre-wrap">{result.answer}</p>
              {result.deckId && (
                <Link to={`/room/${result.deckId}`} className="mt-2 inline-block font-bold underline">
                  Play the new deck
                </Link>
              )}
              <p className="mt-2 text-xs text-muted-foreground">
                {result.steps.map((s) => (s.ok ? s.tool : `${s.tool} (failed)`)).join(" → ") || "no tools used"}
                {" · "}
                {result.inputTokens + result.outputTokens} tokens
              </p>
            </div>
          )}
        </div>
      </Panel>

      {error && <p className="text-sm text-destructive">{error}</p>}

      <Panel title="Your notes">
        <p className="mb-3 text-sm text-muted-foreground">Only you and your coach can search them.</p>
        <form onSubmit={addNote} className="flex flex-col gap-3">
          <Input type="file" accept=".txt,.md" onChange={onFile} aria-label="Load a text file" />
          <Input
            value={noteTitle}
            onChange={(e) => setNoteTitle(e.target.value)}
            aria-label="Note title"
            placeholder="Title"
            maxLength={100}
            required
          />
          <textarea
            value={noteText}
            onChange={(e) => setNoteText(e.target.value)}
            aria-label="Note text"
            placeholder="Paste text, or pick a file above"
            maxLength={100_000}
            rows={4}
            required
            className={area}
          />
          <Button type="submit" variant="outline" className="self-start" disabled={busy}>
            Add note
          </Button>
        </form>
        <ul className="mt-3">
          {notes.map((n) => (
            <li key={n.id} className="flex items-center justify-between gap-3 border-t py-2 text-sm">
              <span className="truncate">{n.title}</span>
              <Button
                variant="ghost"
                size="sm"
                disabled={busy}
                onClick={() => run(() => api(`/api/notes/${n.id}`, "DELETE"))}
              >
                Delete
              </Button>
            </li>
          ))}
        </ul>
      </Panel>

      {sessions.length > 0 && (
        <Panel title="Past sessions">
          {sessions.map((s) => (
            <details key={s.id} className="border-t py-2 text-sm">
              <summary className="cursor-pointer font-bold">{s.question}</summary>
              <p className="mt-2 whitespace-pre-wrap text-muted-foreground">{s.answer}</p>
            </details>
          ))}
        </Panel>
      )}
    </div>
  );
}
