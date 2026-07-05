import { Progress } from "@/components/ui/progress";

export function GenerationProgress({ step, totalSteps, status }: { step: number, totalSteps: number, status: string }) {
  const percentage = (step / totalSteps) * 100;

  return (
    <div className="space-y-2 mt-4 border-t pt-4">
      <div className="flex justify-between text-sm">
        <span className="font-medium">Generation Progress</span>
        <span className="text-gray-500">{Math.round(percentage)}%</span>
      </div>
      <Progress value={percentage} className="h-2" />
      <p className="text-xs text-gray-500 font-mono tracking-tight animate-pulse">
        {status}
      </p>
    </div>
  );
}
