"use client";

import { use } from "react";
import { GeneratorPanel } from "@/components/generator/GeneratorPanel";
import { useAnalysis } from "@/hooks/useAnalysis";
import { Skeleton } from "@/components/ui/skeleton";
import Link from "next/link";
import { ArrowLeft } from "lucide-react";

export default function GeneratePage({ params }: { params: Promise<{ id: string }> }) {
  const resolvedParams = use(params);
  const { data: analysis, isLoading } = useAnalysis(resolvedParams.id);

  if (isLoading) {
    return (
      <div className="space-y-6 max-w-2xl mx-auto mt-8">
        <Skeleton className="h-8 w-64" />
        <Skeleton className="h-[400px] w-full rounded-xl" />
      </div>
    );
  }

  // Check if any animation in the analysis requires GSAP
  const hasGsapInAnalysis = analysis?.animations.some(a => a.tier === "gsap") ?? false;

  return (
    <div className="max-w-3xl mx-auto mt-8 space-y-6">
      <div>
        <Link 
          href={`/projects/${resolvedParams.id}/analyze`}
          className="flex items-center text-sm text-gray-500 hover:text-gray-900 mb-4"
        >
          <ArrowLeft className="h-4 w-4 mr-1" />
          Back to Analysis
        </Link>
        <h1 className="text-2xl font-semibold tracking-tight">Generate Code</h1>
        <p className="text-sm text-gray-500 mt-1">
          Configure output settings for project <span className="font-mono">{resolvedParams.id}</span>
        </p>
      </div>

      <div className="grid md:grid-cols-[2fr_1fr] gap-8">
        <GeneratorPanel projectId={resolvedParams.id} hasGsapInAnalysis={hasGsapInAnalysis} />
        
        <div className="space-y-4">
          <div className="bg-blue-50 border border-blue-100 p-4 rounded-xl text-sm text-blue-900">
            <h4 className="font-semibold mb-2">Generation Context</h4>
            <ul className="list-disc list-inside space-y-1 text-blue-800">
              <li>{analysis?.components.length || 0} components detected</li>
              <li>{Object.keys(analysis?.colors || {}).length} color tokens</li>
              <li>{analysis?.animations.length || 0} animation triggers</li>
            </ul>
          </div>
        </div>
      </div>
    </div>
  );
}
