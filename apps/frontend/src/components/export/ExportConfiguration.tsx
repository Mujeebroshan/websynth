import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/card";
import { DownloadArchiveButton } from "./DownloadArchiveButton";
import { DeployVercelButton } from "./DeployVercelButton";

export function ExportConfiguration({ projectId }: { projectId: string }) {
  return (
    <Card className="w-full max-w-md">
      <CardHeader>
        <CardTitle>Export Options</CardTitle>
      </CardHeader>
      <CardContent className="space-y-4">
        <p className="text-sm text-gray-500 mb-6">
          Your code is ready. Choose how you want to extract it from the WebSynth platform.
        </p>
        <DownloadArchiveButton projectId={projectId} />
        <DeployVercelButton projectId={projectId} />
      </CardContent>
    </Card>
  );
}
