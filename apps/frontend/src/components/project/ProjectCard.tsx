import Link from "next/link";
import { Card, CardHeader, CardTitle, CardDescription, CardContent, CardFooter } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Project } from "@/store/project.store";

export function ProjectCard({ project }: { project: Project }) {
  return (
    <Card className="hover:shadow-md transition-shadow">
      <CardHeader>
        <div className="flex justify-between items-start">
          <CardTitle className="text-lg line-clamp-1">{project.name}</CardTitle>
          <Badge variant={project.status === "active" ? "default" : "secondary"}>
            {project.status}
          </Badge>
        </div>
        <CardDescription className="line-clamp-1">
          {project.url || "Image based project"}
        </CardDescription>
      </CardHeader>
      <CardContent>
        <div className="flex items-center gap-2 text-sm text-gray-500">
          <span>Target:</span>
          <Badge variant="outline" className="uppercase text-xs font-mono">
            {project.output_format}
          </Badge>
        </div>
      </CardContent>
      <CardFooter className="flex justify-between border-t pt-4">
        <span className="text-xs text-gray-400">
          {new Date(project.created_at).toLocaleDateString()}
        </span>
        <Link 
          href={`/projects/${project.id}/analyze`} 
          className="text-sm font-medium text-blue-600 hover:underline"
        >
          View Dashboard
        </Link>
      </CardFooter>
    </Card>
  );
}
