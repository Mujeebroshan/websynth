import { Progress } from "@/components/ui/progress";

export function TokenUsageBar({ current, max }: { current: number, max: number }) {
  const percentage = Math.min((current / max) * 100, 100);
  const isHigh = percentage > 85;

  return (
    <div className="space-y-1">
      <div className="flex justify-between text-xs text-gray-500">
        <span>Token Usage (Daily Free Tier)</span>
        <span className={isHigh ? "text-red-500 font-medium" : ""}>
          {current.toLocaleString()} / {max.toLocaleString()}
        </span>
      </div>
      <Progress value={percentage} className={isHigh ? "bg-red-100 [&>div]:bg-red-500" : ""} />
    </div>
  );
}
