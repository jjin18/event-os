import { useState } from "react";

export default function App() {
  const [brief, setBrief] = useState(
    "Evening meetup for senior infra engineers in SF, 80 cap, 2 sponsors."
  );
  const [plan, setPlan] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);
  const [err, setErr] = useState<string | null>(null);

  async function runPlan() {
    setLoading(true);
    setErr(null);
    setPlan(null);
    try {
      const r = await fetch("/api/agents/ops/plan", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ brief }),
      });
      if (!r.ok) throw new Error(await r.text());
      const data = await r.json();
      setPlan(data.plan_summary as string);
    } catch (e) {
      setErr(e instanceof Error ? e.message : "Request failed");
    } finally {
      setLoading(false);
    }
  }

  return (
    <main style={{ maxWidth: 640, margin: "0 auto", padding: "2rem" }}>
      <h1 style={{ fontWeight: 600, letterSpacing: "-0.02em" }}>Event OS</h1>
      <p style={{ color: "#9aa0ae" }}>
        Ops Agent stub — wire your LangGraph + tools in the API.
      </p>
      <label style={{ display: "block", marginTop: "1.25rem", fontSize: "0.875rem" }}>
        Brief
        <textarea
          value={brief}
          onChange={(e) => setBrief(e.target.value)}
          rows={5}
          style={{
            display: "block",
            width: "100%",
            marginTop: "0.35rem",
            padding: "0.75rem",
            borderRadius: 8,
            border: "1px solid #2a2f3d",
            background: "#161922",
            color: "inherit",
            resize: "vertical",
          }}
        />
      </label>
      <button
        type="button"
        onClick={runPlan}
        disabled={loading}
        style={{
          marginTop: "1rem",
          padding: "0.6rem 1rem",
          borderRadius: 8,
          border: "none",
          background: loading ? "#3d4454" : "#5b8cff",
          color: "#fff",
          cursor: loading ? "not-allowed" : "pointer",
          fontWeight: 500,
        }}
      >
        {loading ? "Planning…" : "Generate plan (stub)"}
      </button>
      {err && (
        <pre
          style={{
            marginTop: "1rem",
            padding: "0.75rem",
            background: "#2a1518",
            borderRadius: 8,
            color: "#f0a8a8",
            overflow: "auto",
          }}
        >
          {err}
        </pre>
      )}
      {plan && (
        <article
          style={{
            marginTop: "1.25rem",
            padding: "1rem",
            background: "#161922",
            borderRadius: 8,
            border: "1px solid #2a2f3d",
            whiteSpace: "pre-wrap",
          }}
        >
          {plan}
        </article>
      )}
    </main>
  );
}
