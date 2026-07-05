"use client";

import { useState } from "react";
import { DeviceViewportSelector, ViewportSize } from "./DeviceViewportSelector";

export function LivePreviewFrame({ projectId }: { projectId: string }) {
  const [viewport, setViewport] = useState<ViewportSize>("desktop");

  const widthClass = 
    viewport === "mobile" ? "max-w-[375px]" :
    viewport === "tablet" ? "max-w-[768px]" :
    "max-w-full";

  return (
    <div className="flex flex-col h-full bg-gray-50 border rounded-xl overflow-hidden">
      <div className="p-3 border-b bg-white flex justify-center">
        <DeviceViewportSelector value={viewport} onChange={setViewport} />
      </div>
      <div className="flex-1 p-4 flex items-center justify-center bg-gray-200 overflow-auto">
        <div className={`w-full h-full bg-white shadow-xl transition-all duration-300 ${widthClass}`}>
          {/* Mock iframe preview */}
          <iframe 
            src={`/api/preview/${projectId}`} 
            className="w-full h-full border-0"
            title="Live Preview"
            sandbox="allow-scripts allow-same-origin"
          />
        </div>
      </div>
    </div>
  );
}
