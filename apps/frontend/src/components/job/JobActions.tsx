import { Button } from "@/components/ui/button";

export function JobActions({ onCancel, onRetry, status }: { onCancel: () => void, onRetry: () => void, status: string }) {
  return (
    <div className="flex gap-2">
      {status === "running" && (
        <Button variant="destructive" onClick={onCancel}>Cancel Job</Button>
      )}
      {(status === "failed" || status === "completed") && (
        <Button variant="outline" onClick={onRetry}>Retry Job</Button>
      )}
    </div>
  );
}
