import { useMutation, useQueryClient } from "@tanstack/react-query";
import { useAuthStore } from "@/store/auth.store";
import { useRouter } from "next/navigation";

// Basic auth hook for handling login/logout logic
export function useAuth() {
  const { setAuth, logout, user, isAuthenticated } = useAuthStore();
  const router = useRouter();
  const queryClient = useQueryClient();

  const loginMutation = useMutation({
    mutationFn: async (credentials: Record<string, string>) => {
      // Mock API call to gateway
      // const res = await fetch('/api/v1/auth/login', { ... });
      // const data = await res.json();
      return {
        user: { id: "1", email: credentials.email, name: "Developer" },
        token: "mock-jwt-token"
      };
    },
    onSuccess: (data) => {
      setAuth(data.user, data.token);
      router.push("/dashboard");
    }
  });

  const performLogout = () => {
    logout();
    queryClient.clear();
    router.push("/login");
  };

  return {
    user,
    isAuthenticated,
    login: loginMutation.mutateAsync,
    isLoggingIn: loginMutation.isPending,
    logout: performLogout
  };
}
