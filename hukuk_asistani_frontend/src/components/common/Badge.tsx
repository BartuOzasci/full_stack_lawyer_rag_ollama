import React from "react";

interface BadgeProps {
  variant?: "default" | "success" | "warning" | "info" | "pdf" | "docx" | "udf";
  children: React.ReactNode;
  className?: string;
}

const variantClasses: Record<string, string> = {
  default:
    "bg-anthracite-100 text-anthracite-700 dark:bg-navy-800 dark:text-anthracite-300",
  success:
    "bg-green-100 text-legal-success dark:bg-green-900/30 dark:text-green-400",
  warning:
    "bg-orange-100 text-legal-warning dark:bg-orange-900/30 dark:text-orange-400",
  info: "bg-blue-100 text-legal-info dark:bg-blue-900/30 dark:text-blue-400",
  pdf: "bg-red-100 text-red-700 dark:bg-red-900/30 dark:text-red-400",
  docx: "bg-blue-100 text-blue-700 dark:bg-blue-900/30 dark:text-blue-400",
  udf: "bg-purple-100 text-purple-700 dark:bg-purple-900/30 dark:text-purple-400",
};

export const Badge: React.FC<BadgeProps> = ({
  variant = "default",
  children,
  className = "",
}) => {
  return (
    <span
      className={`inline-flex items-center px-2 py-0.5 rounded-md text-xs font-medium ${variantClasses[variant]} ${className}`}
    >
      {children}
    </span>
  );
};
