"use client";

import { use } from "react";
import { ExportConfiguration } from "@/components/export/ExportConfiguration";
import Link from "next/link";
import { ArrowLeft, CheckCircle2 } from "lucide-react";

export default function ExportPage({ params }: { params: Promise<{ id: string }> }) {
  const resolvedParams = use(params);

  return (
    <div className="max-w-3xl mx-auto mt-8 space-y-8">
      <div>
        <Link 
          href={`/projects/${resolvedParams.id}/preview`}
          className="flex items-center text-sm text-gray-500 hover:text-gray-900 mb-4"
        >
          <ArrowLeft className="h-4 w-4 mr-1" />
          Back to Preview
        </Link>
        <h1 className="text-2xl font-semibold tracking-tight">Export Project</h1>
        <p className="text-sm text-gray-500 mt-1">
          Extract your production-ready code.
        </p>
      </div>

      <div className="bg-green-50 border border-green-200 rounded-xl p-6 flex gap-4 items-start">
        <CheckCircle2 className="h-6 w-6 text-green-600 shrink-0" />
        <div>
          <h3 className="font-semibold text-green-900">Build Successful</h3>
          <p className="text-sm text-green-800 mt-1">
            WebSynth has finished validating your generated React components and Tailwind CSS.
            The bundle is optimized and ready for deployment.
          </p>
        </div>
      </div>

      <div className="flex justify-center pt-8">
        <ExportConfiguration projectId={resolvedParams.id} />
      </div>
    </div>
  );
}
