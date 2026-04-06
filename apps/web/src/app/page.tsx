"use client";

import { useState } from "react";
import { createJob } from "../lib/api";

export default function HomePage() {
  const [jobId, setJobId] = useState("");
  const [status, setStatus] = useState("");

  return (
    <main style={{ maxWidth: 900, margin: "2rem auto", fontFamily: "sans-serif" }}>
      <h1>NexusAI Compute</h1>
      <p>Multi-cloud GPU jobs with one unified NexusAI experience.</p>
      <button
        onClick={async () => {
          setStatus("Submitting...");
          try {
            const result = await createJob({
              job_type: "infer",
              image: "python:3.11",
              command: "python -c 'print(42)'"
            });
            setJobId(result.job_id);
            setStatus(`Submitted: ${result.state}`);
          } catch (err) {
            setStatus(`Error: ${(err as Error).message}`);
          }
        }}
      >
        Submit Test Job
      </button>
      <p>{status}</p>
      {jobId ? <p>Job ID: {jobId}</p> : null}
    </main>
  );
}
