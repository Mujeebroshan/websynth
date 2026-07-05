import { Label } from "@/components/ui/label";
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select";

export function AnimationLibraryPicker({ value, onChange }: { value: string, onChange: (val: string) => void }) {
  return (
    <div className="space-y-2">
      <Label>Animation Tier</Label>
      <Select value={value} onValueChange={onChange}>
        <SelectTrigger>
          <SelectValue placeholder="Select animation tier" />
        </SelectTrigger>
        <SelectContent>
          <SelectItem value="css">Tier 1: CSS Only (Fastest)</SelectItem>
          <SelectItem value="motion">Tier 2: Framer Motion (MIT)</SelectItem>
          <SelectItem value="gsap">Tier 3: GSAP + ScrollTrigger (Commercial)</SelectItem>
        </SelectContent>
      </Select>
      <p className="text-xs text-gray-500">
        WebSynth can automatically determine the required tier during analysis, or you can force a maximum tier here.
      </p>
    </div>
  );
}
