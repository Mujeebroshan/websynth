"use client";

import { Button } from "@/components/ui/button";
import { Download } from "lucide-react";

export function DownloadArchiveButton({ projectId }: { projectId: string }) {
  const handleDownload = () => {
    // Trigger download from backend
    window.open(`/api/v1/projects/${projectId}/export/zip`, '_blank');
  };

  return (
    <Button onClick={handleDownload} className="w-full justify-start" variant="outline" size="lg">
      <Download className="h-5 w-5 mr-3 text-gray-500" />
      <div className="text-left">
        <div className="font-medium">Download .zip</div>
        <div className="text-xs text-gray-500">Source code and assets</div>
      </div>
    </Button>
  );
}
