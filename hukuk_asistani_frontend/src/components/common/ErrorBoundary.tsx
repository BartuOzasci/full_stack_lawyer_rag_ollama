import { Component, ErrorInfo, ReactNode } from "react";

interface Props {
  children: ReactNode;
  fallback?: ReactNode;
}

interface State {
  hasError: boolean;
  error: Error | null;
}

export class ErrorBoundary extends Component<Props, State> {
  public state: State = { hasError: false, error: null };

  public static getDerivedStateFromError(error: Error): State {
    return { hasError: true, error };
  }

  public componentDidCatch(error: Error, errorInfo: ErrorInfo) {
    console.error("ErrorBoundary:", error, errorInfo);
  }

  public render() {
    if (this.state.hasError) {
      return (
        this.props.fallback || (
          <div className="flex flex-col items-center justify-center min-h-[200px] p-8">
            <div className="text-red-600 dark:text-red-400 text-lg font-semibold mb-2">
              Bir hata oluştu
            </div>
            <p className="text-anthracite-600 dark:text-anthracite-400 text-sm text-center mb-4">
              {this.state.error?.message ||
                "Beklenmeyen bir hata meydana geldi."}
            </p>
            <button
              onClick={() => this.setState({ hasError: false, error: null })}
              className="btn-secondary text-sm"
            >
              Tekrar Dene
            </button>
          </div>
        )
      );
    }

    return this.props.children;
  }
}
