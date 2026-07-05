"use client";

import { useState, useEffect } from "react";
import { useRouter } from "next/navigation";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Card, CardHeader, CardTitle, CardDescription, CardContent, CardFooter } from "@/components/ui/card";
import { Tabs, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { useImageUpload } from "@/hooks/useImageUpload";
import { SettingsModal, LLMSettings, DEFAULT_SETTINGS } from "@/components/SettingsModal";

export default function NewProjectPage() {
  const router = useRouter();
  const [inputType, setInputType] = useState<"url" | "image">("url");
  const [url, setUrl] = useState("");
  const { file, previewUrl, error: uploadError, handleFileSelect, clearSelection } = useImageUpload();
  const [outputFormat, setOutputFormat] = useState<"nextjs" | "html">("nextjs");
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [error, setError] = useState("");
  const [llmSettings, setLlmSettings] = useState<LLMSettings>(DEFAULT_SETTINGS);

  useEffect(() => {
    const saved = localStorage.getItem("websynth_llm_settings");
    if (saved) {
      try {
        setLlmSettings({ ...DEFAULT_SETTINGS, ...JSON.parse(saved) });
      } catch (e) { }
    }
  }, []);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (inputType === "url" && !url) return;
    if (inputType === "image" && !file) return;

    setIsSubmitting(true);
    setError("");

    try {
      const apiUrl = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";
      
      const formData = new FormData();
      formData.append("output_format", outputFormat);
      
      // Append dynamic LLM settings
      formData.append("vision_model", llmSettings.visionModel);
      formData.append("vision_api_key", llmSettings.visionApiKey);
      formData.append("codegen_model", llmSettings.codegenModel);
      formData.append("codegen_api_key", llmSettings.codegenApiKey);
      
      if (inputType === "url") {
        formData.append("url", url);
      } else if (file) {
        formData.append("file", file);
      }
      
      // Changed to form-data for file upload support
      const res = await fetch(`${apiUrl}/api/v1/crawl`, {
        method: "POST",
        body: formData
      });

      if (!res.ok) {
        throw new Error("Failed to start job");
      }

      const data = await res.json();
      
      // Navigate to the live job streaming view
      router.push(`/jobs/${data.job_id}`);

    } catch (err: unknown) {
      const errorMessage = err instanceof Error ? err.message : "An error occurred";
      setError(errorMessage);
      setIsSubmitting(false);
    }
  };

  const isFormValid = inputType === "url" ? url.length > 0 : file !== null;

  return (
    <div className="flex justify-center mt-10">
      <Card className="w-full max-w-lg">
        <form onSubmit={handleSubmit}>
          <CardHeader className="flex flex-row items-center justify-between pb-2">
            <div className="space-y-1">
              <CardTitle>Create New Project</CardTitle>
              <CardDescription>Enter a URL or upload a design to analyze.</CardDescription>
            </div>
            <SettingsModal onSave={setLlmSettings} />
          </CardHeader>
          <CardContent className="space-y-6">
            {(error || uploadError) && (
              <div className="p-3 text-sm text-red-500 bg-red-100 rounded-md">
                {error || uploadError}
              </div>
            )}
            <Tabs value={inputType} onValueChange={(val) => setInputType(val as "url" | "image")} className="w-full">
              <TabsList className="grid w-full grid-cols-2 mb-4">
                <TabsTrigger value="url">URL</TabsTrigger>
                <TabsTrigger value="image">Image Upload</TabsTrigger>
              </TabsList>
              
              {inputType === "url" && (
                <div className="space-y-2">
                  <label className="text-sm font-medium">Target URL</label>
                  <Input
                    type="url"
                    placeholder="https://example.com"
                    value={url}
                    onChange={(e) => setUrl(e.target.value)}
                    required={inputType === "url"}
                  />
                </div>
              )}

              {inputType === "image" && (
                <div className="space-y-2">
                  <label className="text-sm font-medium">Upload Screenshot</label>
                  <div className="border-2 border-dashed rounded-lg p-6 text-center hover:bg-gray-50 transition-colors">
                    {previewUrl ? (
                      <div className="space-y-4">
                        {/* eslint-disable-next-line @next/next/no-img-element */}
                        <img src={previewUrl} alt="Preview" className="max-h-48 mx-auto rounded-md shadow-sm" />
                        <Button type="button" variant="outline" size="sm" onClick={clearSelection}>
                          Remove Image
                        </Button>
                      </div>
                    ) : (
                      <div className="space-y-2">
                        <p className="text-sm text-gray-500">Drag and drop an image, or click to browse.</p>
                        <Input
                          type="file"
                          accept="image/png, image/jpeg, image/webp"
                          className="max-w-xs mx-auto"
                          onChange={(e) => e.target.files && handleFileSelect(e.target.files[0])}
                        />
                      </div>
                    )}
                  </div>
                </div>
              )}
            </Tabs>
            
            <div className="space-y-2">
              <label className="text-sm font-medium">Output Format</label>
              <Tabs
                value={outputFormat}
                onValueChange={(val) => setOutputFormat(val as "nextjs" | "html")}
                className="w-full"
              >
                <TabsList className="grid w-full grid-cols-2">
                  <TabsTrigger value="nextjs">Next.js 16 (App Router)</TabsTrigger>
                  <TabsTrigger value="html">HTML / CSS / Vanilla JS</TabsTrigger>
                </TabsList>
              </Tabs>
            </div>
          </CardContent>
          <CardFooter>
            <Button className="w-full" type="submit" disabled={isSubmitting || !isFormValid}>
              {isSubmitting ? "Starting..." : "Start Analysis"}
            </Button>
          </CardFooter>
        </form>
      </Card>
    </div>
  );
}
