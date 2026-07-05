import { ProviderStatusWidget } from "@/components/dashboard/ProviderStatusWidget";

export default function ProvidersSettingsPage() {
  return (
    <div className="space-y-6">
      <div>
        <h3 className="text-lg font-medium">LLM Providers</h3>
        <p className="text-sm text-gray-500">Monitor health and latency of configured LiteLLM gateway providers.</p>
      </div>
      <div className="max-w-xl">
        <ProviderStatusWidget />
      </div>
    </div>
  );
}
