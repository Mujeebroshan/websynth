import { useQuery } from "@tanstack/react-query";

export interface ProviderStatus {
  name: string;
  status: 'healthy' | 'degraded' | 'offline';
  latency: number;
}

export function useProviderStatus() {
  return useQuery({
    queryKey: ['providerStatus'],
    queryFn: async (): Promise<ProviderStatus[]> => {
      // Mock gateway response for LiteLLM
      return [
        { name: "gemini-3.5-flash", status: "healthy", latency: 240 },
        { name: "gpt-oss-120b", status: "healthy", latency: 850 },
        { name: "llama-4-scout", status: "healthy", latency: 420 },
        { name: "qwen2.5-coder", status: "offline", latency: 0 }
      ];
    },
    refetchInterval: 30000 // poll every 30s
  });
}
