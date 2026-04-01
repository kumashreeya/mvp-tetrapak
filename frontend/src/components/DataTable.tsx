"use client";

import { useState } from "react";
import { TableData } from "@/lib/types";

interface DataTableProps {
  data: TableData;
}

export default function DataTable({ data }: DataTableProps) {
  const [isOpen, setIsOpen] = useState(false);

  if (!data.columns.length || !data.rows.length) return null;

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
        <span className="text-xs">
          Data ({data.rows.length} row{data.rows.length !== 1 ? "s" : ""})
        </span>
      </button>
      {isOpen && (
        <div className="border-t border-gray-600 overflow-x-auto">
          <table className="w-full text-sm">
            <thead>
              <tr className="bg-gray-700">
                {data.columns.map((col, i) => (
                  <th
                    key={i}
                    className="px-3 py-2 text-left text-xs font-medium text-gray-300 uppercase tracking-wider"
                  >
                    {col}
                  </th>
                ))}
              </tr>
            </thead>
            <tbody className="divide-y divide-gray-700">
              {data.rows.map((row, i) => (
                <tr key={i} className="hover:bg-gray-750">
                  {row.map((cell, j) => (
                    <td key={j} className="px-3 py-2 text-gray-300 whitespace-nowrap">
                      {cell === null ? (
                        <span className="text-gray-500 italic">null</span>
                      ) : (
                        String(cell)
                      )}
                    </td>
                  ))}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
