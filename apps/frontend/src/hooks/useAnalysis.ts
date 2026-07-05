import { useQuery } from "@tanstack/react-query";

export interface AnalysisResult {
  id: string;
  project_id: string;
  components: Record<string, unknown>[];
  colors: Record<string, string>;
  animations: { id: string; tier: 'css' | 'motion' | 'gsap'; name: string }[];
}

export function useAnalysis(projectId: string) {
  return useQuery({
    queryKey: ['analysis', projectId],
    queryFn: async (): Promise<AnalysisResult> => {
      // Mock API call
      return {
        id: "ana_1",
        project_id: projectId,
        components: [],
        colors: { primary: "#2563eb", background: "#ffffff" },
        animations: [
          { id: "anim_1", tier: "css", name: "Fade In" },
          { id: "anim_2", tier: "motion", name: "Spring Layout" },
          { id: "anim_3", tier: "gsap", name: "Scroll Parallax" }
        ]
      };
    },
    enabled: !!projectId
  });
}
