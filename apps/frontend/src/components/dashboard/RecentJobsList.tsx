"use client";

import { useJobs } from "@/hooks/useJobs";
import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Skeleton } from "@/components/ui/skeleton";
import Link from "next/link";

export function RecentJobsList() {
  const { data: jobs, isLoading, error } = useJobs();

  if (isLoading) return <Skeleton className="h-64 w-full" />;
  if (error) return <div className="text-red-500">Error loading recent jobs</div>;

  return (
    <Card>
      <CardHeader>
        <div className="flex justify-between items-center">
          <CardTitle className="text-lg">Recent Agent Jobs</CardTitle>
          <Link href="/jobs" className="text-sm text-blue-600 hover:underline">
            View All
          </Link>
        </div>
      </CardHeader>
      <CardContent>
        <div className="space-y-4">
          {jobs?.map((job) => (
            <div key={job.id} className="flex items-center justify-between border-b pb-4 last:border-0 last:pb-0">
              <div>
                <div className="flex items-center gap-2">
                  <span className="font-medium uppercase text-xs tracking-wider text-gray-500">
                    {job.type}
                  </span>
                  <Badge variant={
                    job.status === 'completed' ? 'default' :
                    job.status === 'failed' ? 'destructive' : 'secondary'
                  }>
                    {job.status}
                  </Badge>
                </div>
                <div className="text-sm text-gray-600 mt-1">
                  Project: <Link href={`/projects/${job.project_id}/analyze`} className="hover:underline">{job.project_id}</Link>
                </div>
              </div>
              <div className="text-right text-xs text-gray-400">
                <div>{new Date(job.started_at).toLocaleString()}</div>
                {job.duration_ms && <div>{(job.duration_ms / 1000).toFixed(1)}s elapsed</div>}
              </div>
            </div>
          ))}
          {(!jobs || jobs.length === 0) && (
            <div className="text-sm text-gray-500 text-center py-4">No recent jobs found.</div>
          )}
        </div>
      </CardContent>
    </Card>
  );
}
