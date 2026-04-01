"use client";

import { useState } from "react";

interface GraphQLViewerProps {
  query: string;
}

export default function GraphQLViewer({ query }: GraphQLViewerProps) {
  const [isOpen, setIsOpen] = useState(false);

  return (
    <div className="mt-2 rounded-lg border border-gray-600 overflow-hidden">
      <button
        onClick={() => setIsOpen(!isOpen)}
        className="flex w-full items-center gap-2 px-3 py-2 text-sm text-gray-400 hover:bg-gray-700 transition-colors"
      >
        <svg
          className={`h-4 w-4 transition-transform ${isOpen ? "rotate-90" : ""}`}
          viewBox="0 0 24 24"
          fill="none"
          stroke="currentColor"
          strokeWidth="2"
        >
          <path d="M9 18l6-6-6-6" />
        </svg>
        <span className="font-mono text-xs">GraphQL Query</span>
      </button>
      {isOpen && (
        <pre className="border-t border-gray-600 bg-gray-900 p-3 text-sm text-green-400 overflow-x-auto">
          <code>{query}</code>
        </pre>
      )}
    </div>
  );
}
