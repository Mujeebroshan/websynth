import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Zap, Play, Layers } from "lucide-react";

export type AnimationTier = "CSS" | "MOTION" | "GSAP";

export interface AnimationSpec {
  element: string;
  trigger: string;
  tier: AnimationTier;
  duration: string;
  description: string;
}

interface AnimationInventoryProps {
  animations: AnimationSpec[];
}

function getTierBadge(tier: AnimationTier) {
  switch (tier) {
    case "CSS":
      return <Badge variant="outline" className="bg-blue-50 text-blue-600 border-blue-200"><Layers className="w-3 h-3 mr-1" /> CSS</Badge>;
    case "MOTION":
      return <Badge variant="outline" className="bg-purple-50 text-purple-600 border-purple-200"><Play className="w-3 h-3 mr-1" /> Motion</Badge>;
    case "GSAP":
      return <Badge variant="outline" className="bg-green-50 text-green-600 border-green-200"><Zap className="w-3 h-3 mr-1" /> GSAP</Badge>;
  }
}

export function AnimationInventory({ animations }: AnimationInventoryProps) {
  if (!animations || animations.length === 0) {
    return (
      <Card>
        <CardHeader>
          <CardTitle className="text-lg">Animation Inventory</CardTitle>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-gray-500">No animations detected.</p>
        </CardContent>
      </Card>
    );
  }

  return (
    <Card>
      <CardHeader>
        <CardTitle className="text-lg">Animation Inventory</CardTitle>
      </CardHeader>
      <CardContent>
        <div className="flex flex-col gap-3">
          {animations.map((anim, idx) => (
            <div key={idx} className="flex items-start justify-between p-3 rounded-lg border bg-gray-50/50 dark:bg-gray-900/50">
              <div className="flex flex-col gap-1">
                <div className="flex items-center gap-2">
                  <span className="font-semibold text-sm">{anim.element}</span>
                  <span className="text-xs text-gray-500 bg-gray-100 px-2 py-0.5 rounded-full dark:bg-gray-800">
                    trigger: {anim.trigger}
                  </span>
                </div>
                <p className="text-xs text-gray-600 dark:text-gray-400">
                  {anim.description}
                </p>
                <div className="text-xs text-gray-400 mt-1">Duration: {anim.duration}</div>
              </div>
              <div className="flex-shrink-0">
                {getTierBadge(anim.tier)}
              </div>
            </div>
          ))}
        </div>
      </CardContent>
    </Card>
  );
}
