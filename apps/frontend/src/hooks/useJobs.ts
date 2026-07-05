import { useQuery } from "@tanstack/react-query";

export interface JobSummary {
  id: string;
  project_id: string;
  type: 'crawl' | 'analyze' | 'generate';
  status: 'pending' | 'running' | 'completed' | 'failed';
  started_at: string;
  duration_ms?: number;
}

export function useJobs(projectId?: string) {
  return useQuery({
    queryKey: ['jobs', projectId],
    queryFn: async (): Promise<JobSummary[]> => {
      // Mock API call
      return [
        {
          id: "job_1",
          project_id: projectId || "proj_1",
          type: "generate",
          status: "completed",
          started_at: new Date(Date.now() - 3600000).toISOString(),
          duration_ms: 45000
        },
        {
          id: "job_2",
          project_id: projectId || "proj_1",
          type: "analyze",
          status: "completed",
          started_at: new Date(Date.now() - 3700000).toISOString(),
          duration_ms: 12000
        }
      ];
    }
  });
}
