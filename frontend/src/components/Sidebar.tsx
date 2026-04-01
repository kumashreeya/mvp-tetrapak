"use client";

import { ChatSession } from "@/lib/types";

interface SidebarProps {
  sessions: ChatSession[];
  activeSessionId: string | null;
  onNewChat: () => void;
  onSwitchChat: (id: string) => void;
  onDeleteChat: (id: string) => void;
}

export default function Sidebar({
  sessions,
  activeSessionId,
  onNewChat,
  onSwitchChat,
  onDeleteChat,
}: SidebarProps) {
  return (
    <div className="flex h-full w-64 flex-col border-r border-gray-700 bg-gray-900">
      <div className="p-3">
        <button
          onClick={onNewChat}
          className="flex w-full items-center gap-2 rounded-lg border border-gray-600 px-3 py-2 text-sm text-gray-300 hover:bg-gray-700 transition-colors"
        >
          <svg className="h-4 w-4" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
            <path d="M12 5v14M5 12h14" />
          </svg>
          New Chat
        </button>
      </div>
      <div className="flex-1 overflow-y-auto px-2">
        {sessions.map((session) => (
          <div
            key={session.id}
            className={`group flex items-center rounded-lg px-3 py-2 mb-1 text-sm cursor-pointer transition-colors ${
              session.id === activeSessionId
                ? "bg-gray-700 text-gray-100"
                : "text-gray-400 hover:bg-gray-800 hover:text-gray-200"
            }`}
            onClick={() => onSwitchChat(session.id)}
          >
            <span className="flex-1 truncate">{session.title}</span>
            <button
              onClick={(e) => {
                e.stopPropagation();
                onDeleteChat(session.id);
              }}
              className="ml-2 hidden text-gray-500 hover:text-red-400 group-hover:block"
            >
              <svg className="h-4 w-4" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                <path d="M18 6L6 18M6 6l12 12" />
              </svg>
            </button>
          </div>
        ))}
      </div>
      <div className="border-t border-gray-700 p-3 text-xs text-gray-500">
        Industrial Data Assistant v1.0
      </div>
    </div>
  );
}
