import { Alert, AlertTitle, AlertDescription } from "@/components/ui/alert";

export function JobErrorDisplay({ error }: { error: string | null }) {
  if (!error) return null;

  return (
    <Alert variant="destructive" className="mt-4">
      <AlertTitle>Job Execution Failed</AlertTitle>
      <AlertDescription className="font-mono text-sm mt-2">
        {error}
      </AlertDescription>
    </Alert>
  );
}
