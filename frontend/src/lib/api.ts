export type Agent = { id: string; name: string; role: string };
export type Task = { id: string; title: string; status: string };

const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000";

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`${API_BASE_URL}${path}`, {
    ...init,
    headers: { "Content-Type": "application/json", ...init?.headers },
  });
  if (!response.ok) throw new Error(`API request failed: ${response.status}`);
  return response.status === 204 ? (undefined as T) : response.json();
}

export const api = {
  agents: {
    list: () => request<Agent[]>("/api/v1/agents"),
    create: (agent: Omit<Agent, "id">) => request<Agent>("/api/v1/agents", { method: "POST", body: JSON.stringify(agent) }),
  },
  tasks: {
    list: () => request<Task[]>("/api/v1/tasks"),
  },
};

export function executionSocket(runId: string): WebSocket {
  const base = process.env.NEXT_PUBLIC_WS_BASE_URL ?? "ws://localhost:8000";
  const url = new URL(`${base}/ws/executions/${encodeURIComponent(runId)}`, window.location.href);
  if (url.protocol === "http:") url.protocol = "ws:";
  if (url.protocol === "https:") url.protocol = "wss:";
  return new WebSocket(url);
}
