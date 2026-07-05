import { create } from 'zustand';

export interface Project {
  id: string;
  name: string;
  url?: string;
  created_at: string;
  status: 'active' | 'archived';
  output_format: 'nextjs' | 'html';
}

interface ProjectState {
  projects: Project[];
  setProjects: (projects: Project[]) => void;
  addProject: (project: Project) => void;
}

export const useProjectStore = create<ProjectState>((set) => ({
  projects: [],
  setProjects: (projects) => set({ projects }),
  addProject: (project) => set((state) => ({ projects: [project, ...state.projects] }))
}));
