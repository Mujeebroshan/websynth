"use client";

import { useJobStore } from "@/store/job.store";
import { ScrollArea } from "@/components/ui/scroll-area";
import { useEffect, useRef } from "react";

export function JobLogs() {
  const { logs } = useJobStore();
  const scrollRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (scrollRef.current) {
      scrollRef.current.scrollIntoView({ behavior: "smooth" });
    }
  }, [logs]);

  return (
    <div className="bg-gray-950 text-gray-50 rounded-lg p-4 font-mono text-sm h-96 flex flex-col">
      <div className="text-gray-400 mb-2 border-b border-gray-800 pb-2">Agent Execution Logs</div>
      <ScrollArea className="flex-1">
        <div className="space-y-1 pb-4">
          {logs.map((log, i) => (
            <div key={i} className="flex gap-4">
              <span className="text-gray-500 w-24 flex-shrink-0">
                {new Date(log.timestamp).toLocaleTimeString()}
              </span>
              <span className={
                log.level === 'error' ? 'text-red-400' :
                log.level === 'warn' ? 'text-yellow-400' :
                'text-gray-300'
              }>
                {log.message}
              </span>
            </div>
          ))}
          {logs.length === 0 && (
            <div className="text-gray-600 italic">Waiting for agent to start...</div>
          )}
          <div ref={scrollRef} />
        </div>
      </ScrollArea>
    </div>
  );
}
