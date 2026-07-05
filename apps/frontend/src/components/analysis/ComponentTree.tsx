import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { ChevronRight, LayoutTemplate } from "lucide-react";

export interface ComponentNode {
  name: string;
  type: string;
  children?: ComponentNode[];
}

interface ComponentTreeProps {
  tree: ComponentNode[];
}

function TreeNode({ node, depth = 0 }: { node: ComponentNode; depth?: number }) {
  return (
    <div className="flex flex-col gap-2 w-full">
      <div 
        className="flex items-center gap-2 p-2 rounded-md hover:bg-gray-100 dark:hover:bg-gray-800 transition-colors"
        style={{ paddingLeft: `${depth * 1.5 + 0.5}rem` }}
      >
        <ChevronRight className="h-4 w-4 text-gray-400" />
        <LayoutTemplate className="h-4 w-4 text-indigo-500" />
        <span className="font-medium text-sm">{node.name}</span>
        <Badge variant="outline" className="ml-2 text-xs text-gray-500">
          {node.type}
        </Badge>
      </div>
      {node.children && node.children.length > 0 && (
        <div className="flex flex-col w-full border-l ml-3 pl-1 border-gray-200 dark:border-gray-800">
          {node.children.map((child, idx) => (
            <TreeNode key={idx} node={child} depth={depth + 1} />
          ))}
        </div>
      )}
    </div>
  );
}

export function ComponentTree({ tree }: ComponentTreeProps) {
  if (!tree || tree.length === 0) {
    return (
      <Card>
        <CardHeader>
          <CardTitle className="text-lg">Component Hierarchy</CardTitle>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-gray-500">No components detected.</p>
        </CardContent>
      </Card>
    );
  }

  return (
    <Card>
      <CardHeader>
        <CardTitle className="text-lg">Component Hierarchy</CardTitle>
      </CardHeader>
      <CardContent className="space-y-1">
        {tree.map((node, idx) => (
          <TreeNode key={idx} node={node} />
        ))}
      </CardContent>
    </Card>
  );
}
