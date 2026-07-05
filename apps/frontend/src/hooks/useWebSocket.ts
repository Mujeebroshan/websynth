import { useEffect, useRef } from 'react';
import { useJobStore } from '@/store/job.store';

export function useWebSocket(jobId: string | null) {
  const ws = useRef<WebSocket | null>(null);
  const { updateStatus, addLog, setProgress } = useJobStore();

  useEffect(() => {
    if (!jobId) return;

    // Use environment variable or default to localhost
    const wsUrl = process.env.NEXT_PUBLIC_WS_URL || 'ws://localhost:8000';
    const socket = new WebSocket(`${wsUrl}/ws/jobs/${jobId}/progress`);
    ws.current = socket;

    socket.onopen = () => {
      addLog({
        node: 'system',
        message: 'Connected to job stream',
        level: 'info'
      });
    };

    socket.onmessage = (event) => {
      try {
        const data = JSON.parse(event.data);
        
        // Example payload: { type: 'log', node: 'crawler', message: '...' }
        // or { type: 'status', status: 'completed' }
        // or { type: 'progress', progress: 45 }

        if (data.type === 'log') {
          addLog({
            node: data.node || 'unknown',
            message: data.message,
            level: data.level || 'info'
          });
        } else if (data.type === 'status') {
          updateStatus(data.status, data.node);
        } else if (data.type === 'progress') {
          setProgress(data.progress);
        }
      } catch (error) {
        console.error('Failed to parse WebSocket message:', error);
      }
    };

    socket.onerror = (error) => {
      console.error('WebSocket error:', error);
      addLog({
        node: 'system',
        message: 'WebSocket connection error',
        level: 'error'
      });
    };

    socket.onclose = () => {
      addLog({
        node: 'system',
        message: 'Disconnected from job stream',
        level: 'info'
      });
    };

    return () => {
      if (socket.readyState === WebSocket.OPEN) {
        socket.close();
      }
    };
  }, [jobId, addLog, updateStatus, setProgress]);
}
