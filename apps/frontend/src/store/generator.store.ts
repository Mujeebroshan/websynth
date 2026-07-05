import { create } from 'zustand';

interface GeneratorState {
  selectedModel: string;
  selectedAnimationTier: string;
  setModel: (model: string) => void;
  setAnimationTier: (tier: string) => void;
}

export const useGeneratorStore = create<GeneratorState>((set) => ({
  selectedModel: "gemini-1.5-pro",
  selectedAnimationTier: "css",
  setModel: (model) => set({ selectedModel: model }),
  setAnimationTier: (tier) => set({ selectedAnimationTier: tier }),
}));
