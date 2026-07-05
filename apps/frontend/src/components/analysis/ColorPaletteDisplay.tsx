import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/card";

export interface ColorToken {
  name: string;
  value: string;
  usage: string;
}

interface ColorPaletteDisplayProps {
  colors: ColorToken[];
}

export function ColorPaletteDisplay({ colors }: ColorPaletteDisplayProps) {
  if (!colors || colors.length === 0) {
    return (
      <Card>
        <CardHeader>
          <CardTitle className="text-lg">Color Palette</CardTitle>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-gray-500">No colors extracted.</p>
        </CardContent>
      </Card>
    );
  }

  return (
    <Card>
      <CardHeader>
        <CardTitle className="text-lg">Color Palette</CardTitle>
      </CardHeader>
      <CardContent>
        <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-4">
          {colors.map((color, idx) => (
            <div key={idx} className="flex flex-col gap-2 rounded-lg border p-3">
              <div 
                className="w-full h-12 rounded-md shadow-inner border border-gray-200 dark:border-gray-800"
                style={{ backgroundColor: color.value }}
              />
              <div className="flex flex-col">
                <span className="font-semibold text-sm truncate" title={color.name}>
                  {color.name}
                </span>
                <span className="text-xs font-mono text-gray-500 uppercase">
                  {color.value}
                </span>
                <span className="text-xs text-gray-400 mt-1 truncate" title={color.usage}>
                  {color.usage}
                </span>
              </div>
            </div>
          ))}
        </div>
      </CardContent>
    </Card>
  );
}
