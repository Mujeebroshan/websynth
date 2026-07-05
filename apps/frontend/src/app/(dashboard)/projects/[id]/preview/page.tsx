"use client";

import { use } from "react";
import { LivePreviewFrame } from "@/components/preview/LivePreviewFrame";
import { CodeViewer } from "@/components/preview/CodeViewer";
import Link from "next/link";
import { ArrowLeft, ArrowRight } from "lucide-react";
import { Button } from "@/components/ui/button";

export default function PreviewPage({ params }: { params: Promise<{ id: string }> }) {
  const resolvedParams = use(params);

  // In a real app, this would fetch from useQuery
  const mockCode = `export default function GeneratedHero() {
  return (
    <section className="relative overflow-hidden bg-white text-gray-900 py-24">
      <div className="container mx-auto px-4 relative z-10">
        <h1 className="text-5xl md:text-7xl font-bold tracking-tight mb-6">
          The future of <span className="text-blue-600">design</span>
        </h1>
      </div>
    </section>
  );
}`;

  return (
    <div className="h-[calc(100vh-8rem)] flex flex-col space-y-4">
      <div className="flex justify-between items-center shrink-0">
        <div>
          <Link 
            href={`/projects/${resolvedParams.id}/generate`}
            className="flex items-center text-sm text-gray-500 hover:text-gray-900 mb-2"
          >
            <ArrowLeft className="h-4 w-4 mr-1" />
            Back to Generator
          </Link>
          <h1 className="text-2xl font-semibold tracking-tight">Live Preview</h1>
        </div>
        <Button asChild>
          <Link href={`/projects/${resolvedParams.id}/export`}>
            Continue to Export <ArrowRight className="h-4 w-4 ml-2" />
          </Link>
        </Button>
      </div>

      <div className="flex-1 grid md:grid-cols-2 gap-6 min-h-0">
        <LivePreviewFrame projectId={resolvedParams.id} />
        <CodeViewer code={mockCode} language="tsx" />
      </div>
    </div>
  );
}
