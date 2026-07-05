import { Button } from "@/components/ui/button";
import { Monitor, Tablet, Smartphone } from "lucide-react";

export type ViewportSize = "desktop" | "tablet" | "mobile";

export function DeviceViewportSelector({ value, onChange }: { value: ViewportSize, onChange: (val: ViewportSize) => void }) {
  return (
    <div className="flex items-center gap-2 bg-gray-100 p-1 rounded-md">
      <Button 
        variant={value === "desktop" ? "default" : "ghost"} 
        size="sm" 
        onClick={() => onChange("desktop")}
        className="h-8 px-2"
      >
        <Monitor className="h-4 w-4 mr-2" />
        Desktop
      </Button>
      <Button 
        variant={value === "tablet" ? "default" : "ghost"} 
        size="sm" 
        onClick={() => onChange("tablet")}
        className="h-8 px-2"
      >
        <Tablet className="h-4 w-4 mr-2" />
        Tablet
      </Button>
      <Button 
        variant={value === "mobile" ? "default" : "ghost"} 
        size="sm" 
        onClick={() => onChange("mobile")}
        className="h-8 px-2"
      >
        <Smartphone className="h-4 w-4 mr-2" />
        Mobile
      </Button>
    </div>
  );
}
