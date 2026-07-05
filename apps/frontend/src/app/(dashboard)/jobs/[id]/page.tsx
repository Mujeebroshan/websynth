"use client";

import { useEffect } from "react";
import { useParams, useRouter } from "next/navigation";
import { useJobStore } from "@/store/job.store";
import { useWebSocket } from "@/hooks/useWebSocket";
import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/card";
import { Progress } from "@/components/ui/progress";
import { Badge } from "@/components/ui/badge";
import { ScrollArea } from "@/components/ui/scroll-area";
import { Button } from "@/components/ui/button";

export default function JobStreamPage() {
  const params = useParams();
  const router = useRouter();
  const jobId = params.id as string;

  const { status, progress, logs, currentNode, setJobId, updateStatus, setProgress, addLog } = useJobStore();

  // Initialize store with this job ID and connect websocket
  useEffect(() => {
    if (jobId) {
      setJobId(jobId);
      
      // Check if job is already finished
      const apiUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
      fetch(`${apiUrl}/api/v1/jobs/${jobId}`)
        .then(res => res.json())
        .then(data => {
           if (data.status === 'completed' || data.status === 'failed') {
               updateStatus(data.status as any, `Job ${data.status}`);
               if (data.status === 'completed') {
                   setProgress(100);
                   addLog({ node: 'system', message: 'Job was already completed.', level: 'info' });
               } else {
                   addLog({ node: 'system', message: 'Job failed.', level: 'error' });
               }
           }
        })
        .catch(err => console.error("Failed to fetch initial job status:", err));
    }
  }, [jobId, setJobId, updateStatus, setProgress, addLog]);

  useWebSocket(jobId);

  return (
    <div className="flex flex-col gap-6 max-w-4xl mx-auto w-full mt-6">
      <div className="flex items-center justify-between">
        <h1 className="text-2xl font-bold">Job Pipeline</h1>
        <div className="flex items-center gap-3">
          {status === 'completed' && (
            <Button onClick={() => router.push(`/projects/${jobId}/analyze`)}>
              View Analysis Results
            </Button>
          )}
          <Badge 
            variant={status === 'failed' ? 'destructive' : status === 'completed' ? 'default' : 'secondary'}
          >
            {status.toUpperCase()}
          </Badge>
        </div>
      </div>

      <Card>
        <CardHeader>
          <CardTitle>Current Status: {currentNode || "Initializing..."}</CardTitle>
        </CardHeader>
        <CardContent className="space-y-4">
          <Progress value={progress} className="w-full" />
        </CardContent>
      </Card>

      <Card>
        <CardHeader>
          <CardTitle>Execution Logs</CardTitle>
        </CardHeader>
        <CardContent>
          <ScrollArea className="h-[400px] w-full rounded-md border p-4 bg-gray-950 text-gray-50">
            {logs.map((log, i) => (
              <div key={i} className="mb-2 font-mono text-sm break-all">
                <span className="text-gray-500 mr-2">[{new Date(log.timestamp).toLocaleTimeString()}]</span>
                <span className="text-blue-400 mr-2">[{log.node}]</span>
                <span className={log.level === 'error' ? 'text-red-400' : log.level === 'warn' ? 'text-yellow-400' : ''}>
                  {log.message}
                </span>
              </div>
            ))}
            {logs.length === 0 && (
              <div className="text-gray-500 italic">Waiting for logs...</div>
            )}
          </ScrollArea>
        </CardContent>
      </Card>
    </div>
  );
}
