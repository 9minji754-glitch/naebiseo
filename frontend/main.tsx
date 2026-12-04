import { useEffect, useState } from "react";
import { createRoot } from "react-dom/client";
import { api } from "./api";
import { Chat } from "./Chat";
import { LoginForm } from "@/components/login-form";
import "./style.css";

function App() {
  const [email, setEmail] = useState<string | null | undefined>(undefined);
  useEffect(() => {
    api<{ email: string }>("/me").then((user) => setEmail(user.email), () => setEmail(null));
  }, []);

  if (email === undefined) {
    return (
      <div className="flex min-h-svh items-center justify-center bg-muted p-6">
        <p role="status" className="text-sm text-muted-foreground">로그인 상태 확인 중…</p>
      </div>
    );
  }
  if (!email) {
    return (
      <div className="flex min-h-svh flex-col items-center justify-center bg-muted p-6 md:p-10">
        <div className="w-full max-w-sm md:max-w-4xl">
          <LoginForm onLogin={setEmail} />
        </div>
      </div>
    );
  }
  return <Chat email={email} onLogout={() => setEmail(null)} />;
}

createRoot(document.getElementById("root")!).render(<App />);