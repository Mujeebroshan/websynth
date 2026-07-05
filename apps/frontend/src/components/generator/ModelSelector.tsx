import { Label } from "@/components/ui/label";
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select";

export function ModelSelector({ value, onChange }: { value: string, onChange: (val: string) => void }) {
  return (
    <div className="space-y-2">
      <Label>Code Generation Model</Label>
      <Select value={value} onValueChange={onChange}>
        <SelectTrigger>
          <SelectValue placeholder="Select a model" />
        </SelectTrigger>
        <SelectContent>
          <SelectItem value="gemini-3.5-flash">Gemini 3.5 Flash (Primary)</SelectItem>
          <SelectItem value="gpt-oss-120b">Groq GPT-OSS 120B (Fast Fallback)</SelectItem>
          <SelectItem value="llama-4-scout">Llama 4 Scout 17B (OpenRouter)</SelectItem>
          <SelectItem value="qwen2.5-coder">Qwen 2.5 Coder 7B (Local RTX)</SelectItem>
        </SelectContent>
      </Select>
      <p className="text-xs text-gray-500">
        Choose the LLM that will generate the final React/HTML code from the design tokens.
      </p>
    </div>
  );
}
