"use client";

import { useState } from "react";
import { getJob } from "../../lib/api";

export default function JobsPage() {
  const [jobId, setJobId] = useState("");
  const [state, setState] = useState("");

  return (
    <main style={{ maxWidth: 900, margin: "2rem auto", fontFamily: "sans-serif" }}>
      <h1>NexusAI Jobs</h1>
      <p>Provider details are intentionally abstracted for a consistent user experience.</p>
      <input value={jobId} onChange={(e) => setJobId(e.target.value)} placeholder="job_xxxxx" />
      <button
        onClick={async () => {
          try {
            const data = await getJob(jobId);
            setState(data.state);
          } catch (err) {
            setState(`Error: ${(err as Error).message}`);
          }
        }}
      >
        Check Status
      </button>
      <p>State: {state || "-"}</p>
    </main>
  );
}
