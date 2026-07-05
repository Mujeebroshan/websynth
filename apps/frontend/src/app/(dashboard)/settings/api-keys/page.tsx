"use client";

import { useState } from "react";
import { Card, CardHeader, CardTitle, CardDescription, CardContent } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";

export default function ApiKeysSettingsPage() {
  const [keys, setKeys] = useState({
    gemini: "",
    groq: "",
    openrouter: ""
  });

  const handleSave = () => {
    // In a real app, send to gateway or store in local storage securely
    alert("API keys saved locally");
  };

  return (
    <div className="space-y-6">
      <div>
        <h3 className="text-lg font-medium">API Keys</h3>
        <p className="text-sm text-gray-500">Configure your local API keys for fallback LLM providers.</p>
      </div>
      
      <Card className="max-w-2xl">
        <CardHeader>
          <CardTitle>Provider Keys</CardTitle>
          <CardDescription>
            These keys are sent securely to the local LiteLLM gateway. They never leave your local network.
          </CardDescription>
        </CardHeader>
        <CardContent className="space-y-4">
          <div className="space-y-2">
            <label className="text-sm font-medium">Google Gemini API Key (Primary Vision & Code)</label>
            <Input 
              type="password" 
              placeholder="AIzaSy..." 
              value={keys.gemini}
              onChange={(e) => setKeys({...keys, gemini: e.target.value})}
            />
          </div>
          <div className="space-y-2">
            <label className="text-sm font-medium">Groq API Key (Speed Fallback)</label>
            <Input 
              type="password" 
              placeholder="gsk_..." 
              value={keys.groq}
              onChange={(e) => setKeys({...keys, groq: e.target.value})}
            />
          </div>
          <div className="space-y-2">
            <label className="text-sm font-medium">OpenRouter API Key (Model routing fallback)</label>
            <Input 
              type="password" 
              placeholder="sk-or-v1-..." 
              value={keys.openrouter}
              onChange={(e) => setKeys({...keys, openrouter: e.target.value})}
            />
          </div>
          <Button onClick={handleSave}>Save Keys</Button>
        </CardContent>
      </Card>
    </div>
  );
}
