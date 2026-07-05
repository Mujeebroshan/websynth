"use client";

import { useJobs } from "@/hooks/useJobs";
import { JobCard } from "@/components/job/JobCard";
import { Skeleton } from "@/components/ui/skeleton";

export default function JobsPage() {
  const { data: jobs, isLoading, error } = useJobs();

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-semibold tracking-tight">Agent Jobs</h1>
        <p className="text-sm text-gray-500">History of all execution runs across your projects.</p>
      </div>

      {isLoading && (
        <div className="space-y-4">
          <Skeleton className="h-24 w-full" />
          <Skeleton className="h-24 w-full" />
          <Skeleton className="h-24 w-full" />
        </div>
      )}

      {error && (
        <div className="p-4 bg-red-50 text-red-600 rounded-lg">Failed to load jobs history.</div>
      )}

      {jobs && jobs.length === 0 && (
        <div className="text-center py-12 border-2 border-dashed rounded-xl">
          <h3 className="text-lg font-medium text-gray-900">No jobs found</h3>
        </div>
      )}

      {jobs && jobs.length > 0 && (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {jobs.map((job) => (
            <JobCard 
              key={job.id} 
              title={`Job ${job.id}`} 
              status={job.status} 
              progress={job.status === "completed" ? 100 : job.status === "running" ? 45 : 0} 
            />
          ))}
        </div>
      )}
    </div>
  );
}
