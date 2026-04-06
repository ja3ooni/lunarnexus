const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

export type CreateJobPayload = {
  job_type: "train" | "infer";
  image: string;
  command: string;
  gpu_count?: number;
  priority?: number;
  metadata?: Record<string, string>;
};

export async function createJob(payload: CreateJobPayload) {
  const res = await fetch(`${API_URL}/jobs`, {
    method: "POST",
    headers: { "content-type": "application/json" },
    body: JSON.stringify(payload),
    cache: "no-store"
  });
  if (!res.ok) throw new Error("Unable to submit job");
  return res.json();
}

export async function getJob(jobId: string) {
  const res = await fetch(`${API_URL}/jobs/${jobId}`, { cache: "no-store" });
  if (!res.ok) throw new Error("Unable to load job");
  return res.json();
}
