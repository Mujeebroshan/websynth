"use client";

import { Button } from "@/components/ui/button";
import { Cloud } from "lucide-react";

export function DeployVercelButton({ projectId }: { projectId: string }) {
  const handleDeploy = () => {
    // Navigate to Vercel integration flow
    window.open(`https://vercel.com/new/clone?repository-url=https://github.com/websynth/project-${projectId}`, '_blank');
  };

  return (
    <Button onClick={handleDeploy} className="w-full justify-start" variant="outline" size="lg">
      <Cloud className="h-5 w-5 mr-3 text-blue-500" />
      <div className="text-left">
        <div className="font-medium">Deploy to Vercel</div>
        <div className="text-xs text-gray-500">Instant live URL</div>
      </div>
    </Button>
  );
}
