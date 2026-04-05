import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import KeywordPage from "./pages/KeywordPage";

const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      retry: 1,
      refetchOnWindowFocus: false,
    },
  },
});

function App() {
  return (
    <QueryClientProvider client={queryClient}>
      <KeywordPage />
    </QueryClientProvider>
  );
}

export default App;
