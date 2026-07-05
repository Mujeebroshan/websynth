import Link from "next/link";

export default function AuthLayout({ children }: { children: React.ReactNode }) {
  return (
    <div className="min-h-screen flex flex-col items-center justify-center bg-gray-50 dark:bg-gray-950">
      <div className="absolute top-4 left-4">
        <Link href="/" className="text-xl font-bold tracking-tight">
          WebSynth
        </Link>
      </div>
      <div className="w-full max-w-md p-6">
        {children}
      </div>
    </div>
  );
}
