"use client";

import { useState, useEffect } from "react";
import { Settings } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import {
  Dialog,
  DialogContent,
  DialogDescription,
  DialogFooter,
  DialogHeader,
  DialogTitle,
  DialogTrigger,
} from "@/components/ui/dialog";
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from "@/components/ui/select";

export interface LLMSettings {
  visionProvider: string;
  visionModel: string;
  visionApiKey: string;
  codegenProvider: string;
  codegenModel: string;
  codegenApiKey: string;
}

export const DEFAULT_SETTINGS: LLMSettings = {
  visionProvider: "gemini",
  visionModel: "gemini/gemini-3.5-flash",
  visionApiKey: "",
  codegenProvider: "groq",
  codegenModel: "groq/llama3-70b-8192",
  codegenApiKey: "",
};

export function SettingsModal({ onSave }: { onSave?: (settings: LLMSettings) => void }) {
  const [open, setOpen] = useState(false);
  const [settings, setSettings] = useState<LLMSettings>(DEFAULT_SETTINGS);

  // Load from local storage on mount
  useEffect(() => {
    const saved = localStorage.getItem("websynth_llm_settings");
    if (saved) {
      try {
        setSettings({ ...DEFAULT_SETTINGS, ...JSON.parse(saved) });
      } catch (e) {
        console.error("Failed to parse settings", e);
      }
    }
  }, []);

  const handleSave = () => {
    localStorage.setItem("websynth_llm_settings", JSON.stringify(settings));
    if (onSave) onSave(settings);
    setOpen(false);
  };

  const updateSetting = (key: keyof LLMSettings, value: string) => {
    setSettings((prev) => ({ ...prev, [key]: value }));
  };

  // Automatically update the default model when provider changes to give users a hint
  const handleVisionProviderChange = (provider: string) => {
    let model = settings.visionModel;
    if (provider === "gemini") model = "gemini/gemini-3.5-flash";
    if (provider === "openrouter") model = "openrouter/anthropic/claude-3-haiku";
    if (provider === "ollama") model = "ollama/gemma3:4b";
    
    setSettings(prev => ({ ...prev, visionProvider: provider, visionModel: model }));
  };

  const handleCodegenProviderChange = (provider: string) => {
    let model = settings.codegenModel;
    if (provider === "groq") model = "groq/llama3-70b-8192";
    if (provider === "gemini") model = "gemini/gemini-3.5-flash";
    if (provider === "openrouter") model = "openrouter/anthropic/claude-3.5-sonnet";
    if (provider === "ollama") model = "ollama/qwen2.5-coder:7b";
    
    setSettings(prev => ({ ...prev, codegenProvider: provider, codegenModel: model }));
  };

  return (
    <Dialog open={open} onOpenChange={setOpen}>
      <DialogTrigger asChild>
        <Button variant="outline" size="sm" className="gap-2">
          <Settings className="h-4 w-4" />
          Settings
        </Button>
      </DialogTrigger>
      <DialogContent className="sm:max-w-[500px]">
        <DialogHeader>
          <DialogTitle>LLM Provider Settings</DialogTitle>
          <DialogDescription>
            Configure your own API keys to bypass rate limits. Keys are stored locally in your browser.
          </DialogDescription>
        </DialogHeader>
        
        <div className="space-y-6 py-4">
          <div className="space-y-4">
            <h4 className="text-sm font-medium leading-none">Vision Tasks (Analyzer)</h4>
            <div className="grid gap-4 bg-muted/50 p-4 rounded-lg">
              <div className="grid gap-2">
                <Label htmlFor="vision-provider">Provider</Label>
                <Select value={settings.visionProvider} onValueChange={handleVisionProviderChange}>
                  <SelectTrigger id="vision-provider">
                    <SelectValue placeholder="Select provider" />
                  </SelectTrigger>
                  <SelectContent>
                    <SelectItem value="gemini">Google Gemini</SelectItem>
                    <SelectItem value="openrouter">OpenRouter</SelectItem>
                    <SelectItem value="ollama">Local (Ollama)</SelectItem>
                  </SelectContent>
                </Select>
              </div>
              
              <div className="grid gap-2">
                <Label htmlFor="vision-model">Model Name</Label>
                <Input 
                  id="vision-model" 
                  value={settings.visionModel} 
                  onChange={(e) => updateSetting("visionModel", e.target.value)} 
                />
              </div>

              <div className="grid gap-2">
                <Label htmlFor="vision-api-key">API Key (Optional)</Label>
                <Input 
                  id="vision-api-key" 
                  type="password" 
                  placeholder="leave blank to use default backend key"
                  value={settings.visionApiKey} 
                  onChange={(e) => updateSetting("visionApiKey", e.target.value)} 
                />
              </div>
            </div>
          </div>

          <div className="space-y-4">
            <h4 className="text-sm font-medium leading-none">Coding Tasks (Generator)</h4>
            <div className="grid gap-4 bg-muted/50 p-4 rounded-lg">
              <div className="grid gap-2">
                <Label htmlFor="codegen-provider">Provider</Label>
                <Select value={settings.codegenProvider} onValueChange={handleCodegenProviderChange}>
                  <SelectTrigger id="codegen-provider">
                    <SelectValue placeholder="Select provider" />
                  </SelectTrigger>
                  <SelectContent>
                    <SelectItem value="groq">Groq</SelectItem>
                    <SelectItem value="gemini">Google Gemini</SelectItem>
                    <SelectItem value="openrouter">OpenRouter</SelectItem>
                    <SelectItem value="ollama">Local (Ollama)</SelectItem>
                  </SelectContent>
                </Select>
              </div>
              
              <div className="grid gap-2">
                <Label htmlFor="codegen-model">Model Name</Label>
                <Input 
                  id="codegen-model" 
                  value={settings.codegenModel} 
                  onChange={(e) => updateSetting("codegenModel", e.target.value)} 
                />
              </div>

              <div className="grid gap-2">
                <Label htmlFor="codegen-api-key">API Key (Optional)</Label>
                <Input 
                  id="codegen-api-key" 
                  type="password" 
                  placeholder="leave blank to use default backend key"
                  value={settings.codegenApiKey} 
                  onChange={(e) => updateSetting("codegenApiKey", e.target.value)} 
                />
              </div>
            </div>
          </div>
        </div>

        <DialogFooter>
          <Button onClick={handleSave}>Save changes</Button>
        </DialogFooter>
      </DialogContent>
    </Dialog>
  );
}
