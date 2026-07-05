import { Alert, AlertTitle, AlertDescription } from "@/components/ui/alert";
import { AlertTriangle } from "lucide-react";

export function GSAPLicenseWarning({ show }: { show: boolean }) {
  if (!show) return null;

  return (
    <Alert variant="destructive" className="bg-orange-50 border-orange-200 text-orange-900">
      <AlertTriangle className="h-4 w-4 text-orange-600" />
      <AlertTitle className="text-orange-800">Commercial License Warning (GSAP)</AlertTitle>
      <AlertDescription className="text-sm mt-1">
        WebSynth detected complex scroll timelines requiring GSAP Tier 3. 
        Note that GSAP&apos;s standard license prohibits use in &quot;Commercial Site Builders&quot;. 
        If you are building a tool that competes with Webflow, you must purchase a Business Green license or downgrade this run to Tier 2 (Motion).
      </AlertDescription>
    </Alert>
  );
}
