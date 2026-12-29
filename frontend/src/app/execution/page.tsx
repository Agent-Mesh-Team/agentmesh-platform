"use client";

import { useEffect, useState } from "react";
import { executionSocket } from "../../lib/api";

export default function ExecutionCenter() {
  const [logs, setLogs] = useState<string[]>([]);
  const [runId, setRunId] = useState("demo-run");

  useEffect(() => {
    const socket = executionSocket(runId);
    socket.onmessage = (event) => setLogs((current) => [...current, event.data]);
    return () => socket.close();
  }, [runId]);

  return (
    <main style={{ padding: 24 }}>
      <h1>Execution Center</h1>
      <label>Run ID <input value={runId} onChange={(event) => setRunId(event.target.value)} /></label>
      <h2>Live log</h2>
      <pre>{logs.join("\n") || "Waiting for messages…"}</pre>
      <h2>Approval</h2>
      <button onClick={() => setLogs((current) => [...current, "Approval granted"])}>Approve</button>
      <button onClick={() => setLogs((current) => [...current, "Approval rejected"])}>Reject</button>
    </main>
  );
}
