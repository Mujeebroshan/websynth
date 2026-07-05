"use client";

import { useEffect, useState } from "react";
import { useParams, useRouter } from "next/navigation";
import { ComponentTree } from "@/components/analysis/ComponentTree";
import { ColorPaletteDisplay } from "@/components/analysis/ColorPaletteDisplay";
import { AnimationInventory } from "@/components/analysis/AnimationInventory";
import { Button } from "@/components/ui/button";
import { ArrowRight, ArrowLeft } from "lucide-react";

export default function AnalyzePage() {
  const params = useParams();
  const router = useRouter();
  const jobId = params.id as string;
  const [loading, setLoading] = useState(true);
  const [analysisData, setAnalysisData] = useState<any>(null);

  useEffect(() => {
    if (!jobId) return;
    
    const apiUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
    fetch(`${apiUrl}/api/v1/jobs/${jobId}/analysis`)
      .then(res => res.json())
      .then(data => {
        // Map backend schema to frontend component props
        
        // Transform component tree (recursively map children)
        const formatNode = (node: any): any => {
           if (!node) return null;
           return {
               name: node.name || node.type || "Element",
               type: node.type || "div",
               children: Array.isArray(node.children) ? node.children.map(formatNode) : []
           };
        };
        
        const tree = data.component_tree ? [formatNode(data.component_tree)] : [];
        
        // Transform colors map to array
        const colorsData = data.design_tokens?.colors || {};
        const colors = Object.keys(colorsData).map(key => ({
            name: key,
            value: colorsData[key].value || colorsData[key],
            usage: colorsData[key].usage || "General usage"
        }));
        
        // Transform animations
        const animations = Array.isArray(data.animation_inventory) ? data.animation_inventory.map((anim: any) => ({
            element: anim.element_id || "Element",
            trigger: anim.trigger || "On Load",
            tier: anim.library || "CSS",
            duration: anim.duration || "0.3s",
            description: anim.description || "Animation"
        })) : [];

        setAnalysisData({ tree, colors, animations });
        setLoading(false);
      })
      .catch(err => {
        console.error("Failed to fetch analysis", err);
        setAnalysisData({ tree: [], colors: [], animations: [] });
        setLoading(false);
      });
  }, [jobId]);

  if (loading || !analysisData) {
    return <div className="p-8 text-center text-gray-500 animate-pulse">Loading analysis results...</div>;
  }

  return (
    <div className="flex flex-col gap-6 w-full max-w-6xl mx-auto mt-4">
      <div className="flex items-center justify-between border-b pb-4">
        <div>
          <h1 className="text-3xl font-bold tracking-tight">Analysis Results</h1>
          <p className="text-gray-500 mt-1">Review the reverse engineered architecture before generating code.</p>
        </div>
        <div className="flex gap-3">
          <Button variant="outline" onClick={() => router.push(`/jobs/${jobId}`)}>
            <ArrowLeft className="w-4 h-4 mr-2" /> Back to Job
          </Button>
          <Button onClick={() => alert("Continuing to Generator Panel (Phase 6b)")}>
            Generate Code <ArrowRight className="w-4 h-4 ml-2" />
          </Button>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
        {/* Left Column: Structural */}
        <div className="lg:col-span-4 flex flex-col gap-6">
          <ComponentTree tree={analysisData.tree} />
        </div>

        {/* Right Column: Visuals & Interactivity */}
        <div className="lg:col-span-8 flex flex-col gap-6">
          <ColorPaletteDisplay colors={analysisData.colors} />
          <AnimationInventory animations={analysisData.animations} />
        </div>
      </div>
    </div>
  );
}
