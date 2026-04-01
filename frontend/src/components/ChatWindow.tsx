"use client";

import { useEffect, useRef } from "react";
import { ChatMessage as ChatMessageType } from "@/lib/types";
import ChatMessage from "./ChatMessage";
import ChatInput from "./ChatInput";

interface ChatWindowProps {
  messages: ChatMessageType[];
  onSend: (message: string) => void;
  isLoading: boolean;
}

export default function ChatWindow({ messages, onSend, isLoading }: ChatWindowProps) {
  const bottomRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  return (
    <div className="flex flex-1 flex-col h-full">
      <div className="flex-1 overflow-y-auto p-4">
        <div className="mx-auto max-w-3xl">
          {messages.length === 0 && (
            <div className="flex flex-col items-center justify-center h-full min-h-[60vh] text-center">
              <div className="text-4xl mb-4">&#9881;</div>
              <h2 className="text-xl font-semibold text-gray-300 mb-2">
                Industrial Data Assistant
              </h2>
              <p className="text-gray-500 max-w-md">
                Ask questions about your production data in plain English. For example:
              </p>
              <div className="mt-4 space-y-2 text-sm text-gray-400">
                <p>&quot;Show me all machines on Line 1&quot;</p>
                <p>&quot;What downtime did Filler A3 have in March?&quot;</p>
                <p>&quot;Which machine has the highest defect rate?&quot;</p>
                <p>&quot;Show production logs for the morning shift&quot;</p>
              </div>
            </div>
          )}
          {messages.map((msg) => (
            <ChatMessage key={msg.id} message={msg} />
          ))}
          {isLoading && (
            <div className="flex justify-start mb-4">
              <div className="rounded-2xl rounded-bl-sm bg-gray-700 px-4 py-3">
                <div className="flex items-center gap-2 text-gray-400">
                  <svg className="h-4 w-4 animate-spin" viewBox="0 0 24 24">
                    <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" fill="none" />
                    <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4z" />
                  </svg>
                  <span className="text-sm">Analyzing your question...</span>
                </div>
              </div>
            </div>
          )}
          <div ref={bottomRef} />
        </div>
      </div>
      <ChatInput onSend={onSend} disabled={isLoading} />
    </div>
  );
}
