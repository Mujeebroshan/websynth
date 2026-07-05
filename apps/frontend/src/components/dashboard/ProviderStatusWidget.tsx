"use client";

import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { useProviderStatus } from "@/hooks/useProviderStatus";

export function ProviderStatusWidget() {
  const { data: providers, isLoading, error } = useProviderStatus();

  if (isLoading) return <div className="text-sm text-gray-500">Checking LLM providers...</div>;
  if (error) return <div className="text-sm text-red-500">Failed to load provider status.</div>;

  return (
    <Card>
      <CardHeader>
        <CardTitle className="text-sm font-medium">LLM Provider Status</CardTitle>
      </CardHeader>
      <CardContent>
        <div className="space-y-4">
          {providers?.map((provider) => (
            <div key={provider.name} className="flex items-center justify-between">
              <span className="text-sm font-medium">{provider.name}</span>
              <div className="flex items-center gap-2">
                {provider.latency > 0 && (
                  <span className="text-xs text-gray-500">{provider.latency}ms</span>
                )}
                <Badge variant={
                  provider.status === "healthy" ? "default" :
                  provider.status === "degraded" ? "secondary" : "destructive"
                }>
                  {provider.status}
                </Badge>
              </div>
            </div>
          ))}
        </div>
      </CardContent>
    </Card>
  );
}
