"use client";

import { useState } from "react";
import { api } from "../../lib/api";

export default function Studio() {
  const [name, setName] = useState("");
  const [message, setMessage] = useState("");

  async function createAgent() {
    await api.agents.create({ name, role: "worker" });
    setMessage(`Created ${name}`);
  }

  return (
    <main style={{ padding: 24 }}>
      <h1>Agent Studio</h1>
      <input aria-label="Agent name" value={name} onChange={(event) => setName(event.target.value)} />
      <button onClick={createAgent} disabled={!name}>Create agent</button>
      <p>{message}</p>
    </main>
  );
}
