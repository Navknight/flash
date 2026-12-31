// Tiny client for any OpenAI-compatible API (Workers AI, Groq, Ollama, ...), with OTel spans.
import { SpanStatusCode, trace, type Span } from "@opentelemetry/api";
import { OTLPTraceExporter } from "@opentelemetry/exporter-trace-otlp-http";
import { BatchSpanProcessor, ConsoleSpanExporter, NodeTracerProvider } from "@opentelemetry/sdk-trace-node";

// OTEL_TRACES_EXPORTER=console|otlp; unset means spans are not exported
const kind = process.env.OTEL_TRACES_EXPORTER;
if (kind === "console" || kind === "otlp") {
  const exporter = kind === "otlp" ? new OTLPTraceExporter() : new ConsoleSpanExporter();
  new NodeTracerProvider({ spanProcessors: [new BatchSpanProcessor(exporter)] }).register();
}

export function span<T>(name: string, attributes: Record<string, string | number>, fn: (s: Span) => Promise<T>) {
  return trace.getTracer("coach").startActiveSpan(name, { attributes }, async (s) => {
    try {
      return await fn(s);
    } catch (err) {
      s.setStatus({ code: SpanStatusCode.ERROR, message: (err as Error).message });
      throw err;
    } finally {
      s.end();
    }
  });
}

export type ToolCall = { id: string; type: "function"; function: { name: string; arguments: string } };
export type Message = {
  role: "system" | "user" | "assistant" | "tool";
  content: string | null;
  tool_calls?: ToolCall[];
  tool_call_id?: string;
};
export type Reply = { content: string | null; toolCalls: ToolCall[]; inputTokens: number; outputTokens: number };
export type Model = (messages: Message[], tools: object[]) => Promise<Reply>;
export type Embed = (texts: string[]) => Promise<number[][] | null>;

export const llmConfigured = () => Boolean(process.env.LLM_BASE_URL && process.env.LLM_MODEL);

async function post(path: string, body: object) {
  const res = await fetch(`${process.env.LLM_BASE_URL!.replace(/\/$/, "")}${path}`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      ...(process.env.LLM_API_KEY && { Authorization: `Bearer ${process.env.LLM_API_KEY}` }),
    },
    body: JSON.stringify(body),
    signal: AbortSignal.timeout(Number(process.env.LLM_TIMEOUT_MS ?? 90_000)),
  });
  // the provider's error body stays out of the message: it can reach the user
  if (!res.ok) throw Object.assign(new Error(`Model provider returned ${res.status}`), { statusCode: 502 });
  return (await res.json()) as any;
}

export const chat: Model = (messages, tools) => {
  const model = process.env.LLM_MODEL!;
  return span("llm.chat", { "gen_ai.request.model": model }, async (s) => {
    const data = await post("/chat/completions", {
      model,
      messages,
      temperature: 0,
      max_tokens: 1500,
      ...(tools.length && { tools }),
    });
    const msg = data.choices?.[0]?.message ?? {};
    const reply = {
      content: typeof msg.content === "string" ? msg.content : null,
      toolCalls: (msg.tool_calls ?? []) as ToolCall[],
      inputTokens: data.usage?.prompt_tokens ?? 0,
      outputTokens: data.usage?.completion_tokens ?? 0,
    };
    s.setAttributes({ "gen_ai.usage.input_tokens": reply.inputTokens, "gen_ai.usage.output_tokens": reply.outputTokens });
    return reply;
  });
};

// null = no embedding model configured; search then uses full text only
export const embed: Embed = async (texts) => {
  const model = process.env.EMBED_MODEL;
  if (!model || !process.env.LLM_BASE_URL) return null;
  return span("llm.embed", { "gen_ai.request.model": model, texts: texts.length }, async (s) => {
    const data = await post("/embeddings", { model, input: texts });
    s.setAttribute("gen_ai.usage.input_tokens", data.usage?.prompt_tokens ?? 0);
    return data.data.map((d: { embedding: number[] }) => d.embedding);
  });
};
