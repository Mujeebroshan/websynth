import { useQuery } from "@tanstack/react-query";
import { useProjectStore, Project } from "@/store/project.store";
import { useEffect } from "react";

export function useProjects() {
  const setProjects = useProjectStore((state) => state.setProjects);

  const query = useQuery({
    queryKey: ['projects'],
    queryFn: async (): Promise<Project[]> => {
      // Mock API call to gateway
      return [
        {
          id: "proj_1",
          name: "Acme Landing Page",
          url: "https://acme.inc",
          created_at: new Date().toISOString(),
          status: "active",
          output_format: "nextjs"
        },
        {
          id: "proj_2",
          name: "Internal Dashboard",
          created_at: new Date(Date.now() - 86400000).toISOString(),
          status: "active",
          output_format: "html"
        }
      ];
    }
  });

  useEffect(() => {
    if (query.data) {
      setProjects(query.data);
    }
  }, [query.data, setProjects]);

  return query;
}
