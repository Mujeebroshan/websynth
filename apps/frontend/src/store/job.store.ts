import { create } from 'zustand';

export type JobStatus = 'idle' | 'running' | 'completed' | 'failed';

export interface JobLog {
  timestamp: string;
  node: string;
  message: string;
  level?: 'info' | 'warn' | 'error';
}

export interface JobState {
  jobId: string | null;
  status: JobStatus;
  currentNode: string | null;
  logs: JobLog[];
  progress: number; // 0 to 100
  
  // Actions
  setJobId: (id: string) => void;
  updateStatus: (status: JobStatus, node?: string) => void;
  addLog: (log: Omit<JobLog, 'timestamp'>) => void;
  setProgress: (progress: number) => void;
  reset: () => void;
}

export const useJobStore = create<JobState>((set) => ({
  jobId: null,
  status: 'idle',
  currentNode: null,
  logs: [],
  progress: 0,

  setJobId: (id) => set({ jobId: id, status: 'running', logs: [], progress: 0 }),
  
  updateStatus: (status, node) => set((state) => ({
    status,
    currentNode: node ?? state.currentNode,
  })),

  addLog: (log) => set((state) => ({
    logs: [
      ...state.logs,
      { ...log, timestamp: new Date().toISOString() }
    ]
  })),

  setProgress: (progress) => set({ progress }),

  reset: () => set({
    jobId: null,
    status: 'idle',
    currentNode: null,
    logs: [],
    progress: 0
  }),
}));
