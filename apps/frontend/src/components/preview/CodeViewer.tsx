import { ScrollArea } from "@/components/ui/scroll-area";

export function CodeViewer({ code, language = "tsx" }: { code: string, language?: string }) {
  return (
    <div className="h-full flex flex-col border rounded-xl overflow-hidden">
      <div className="bg-gray-900 text-gray-400 text-xs px-4 py-2 border-b border-gray-800 flex justify-between">
        <span>Generated Code</span>
        <span className="uppercase">{language}</span>
      </div>
      <ScrollArea className="flex-1 bg-gray-950">
        <pre className="p-4 text-sm font-mono text-gray-300">
          <code>{code}</code>
        </pre>
      </ScrollArea>
    </div>
  );
}
