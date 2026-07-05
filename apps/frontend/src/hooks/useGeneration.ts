import { useMutation } from "@tanstack/react-query";

export interface GenerationParams {
  projectId: string;
  model: string;
  allowGsap: boolean;
}

export function useGeneration() {
  return useMutation({
    mutationFn: async (params: GenerationParams) => {
      // Mock API call to gateway
      // return fetch(`/api/v1/projects/${params.projectId}/generate`, { method: 'POST', body: JSON.stringify(params) })
      console.log("Mock triggering generation with:", params);
      return { jobId: "job_new_123" };
    }
  });
}
