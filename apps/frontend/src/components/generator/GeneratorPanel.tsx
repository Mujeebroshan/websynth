"use client";

import { useState } from "react";
import { Card, CardHeader, CardTitle, CardContent, CardFooter } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { useGeneration } from "@/hooks/useGeneration";
import { ModelSelector } from "./ModelSelector";
import { AnimationLibraryPicker } from "./AnimationLibraryPicker";
import { GSAPLicenseWarning } from "./GSAPLicenseWarning";
import { GenerationProgress } from "./GenerationProgress";
import { TokenUsageBar } from "./TokenUsageBar";
import { useRouter } from "next/navigation";

export function GeneratorPanel({ projectId, hasGsapInAnalysis }: { projectId: string, hasGsapInAnalysis: boolean }) {
  const [model, setModel] = useState("gemini-3.5-flash");
  const [animTier, setAnimTier] = useState("motion");
  const { mutateAsync: generate, isPending } = useGeneration();
  const router = useRouter();

  const handleGenerate = async () => {
    try {
      const res = await generate({ projectId, model, allowGsap: animTier === "gsap" });
      router.push(`/jobs/${res.jobId}`);
    } catch (err) {
      console.error(err);
    }
  };

  const showGsapWarning = hasGsapInAnalysis && animTier === "gsap";

  return (
    <Card className="w-full max-w-lg">
      <CardHeader>
        <CardTitle>Code Generation Settings</CardTitle>
      </CardHeader>
      <CardContent className="space-y-6">
        <ModelSelector value={model} onChange={setModel} />
        <AnimationLibraryPicker value={animTier} onChange={setAnimTier} />
        <GSAPLicenseWarning show={showGsapWarning} />
        <TokenUsageBar current={145000} max={1000000} />
        
        {isPending && (
          <GenerationProgress step={1} totalSteps={10} status="Initializing LangGraph generation pipeline..." />
        )}
      </CardContent>
      <CardFooter>
        <Button 
          className="w-full" 
          size="lg" 
          onClick={handleGenerate} 
          disabled={isPending}
        >
          {isPending ? "Generating Code..." : "Start Generation"}
        </Button>
      </CardFooter>
    </Card>
  );
}
