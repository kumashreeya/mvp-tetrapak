"use client";

import { useState, useCallback, useEffect } from "react";
import { ChatSession, ChatMessage } from "@/lib/types";
import { sendChatMessage } from "@/lib/api";

const STORAGE_KEY = "industrial-assistant-sessions";

function generateId(): string {
  return Math.random().toString(36).substring(2, 10) + Date.now().toString(36);
}

function createSession(): ChatSession {
  return {
    id: generateId(),
    title: "New Chat",
    messages: [],
    created_at: Date.now(),
  };
}

function loadSessions(): ChatSession[] {
  if (typeof window === "undefined") return [];
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (raw) return JSON.parse(raw);
  } catch {}
  return [];
}

function saveSessions(sessions: ChatSession[]) {
  if (typeof window === "undefined") return;
  try {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(sessions));
  } catch {}
}

export function useChat() {
  const [sessions, setSessions] = useState<ChatSession[]>([]);
  const [activeSessionId, setActiveSessionId] = useState<string>("");
  const [isLoading, setIsLoading] = useState(false);

  // Load from localStorage on mount
  useEffect(() => {
    const loaded = loadSessions();
    if (loaded.length > 0) {
      setSessions(loaded);
      setActiveSessionId(loaded[0].id);
    } else {
      const first = createSession();
      setSessions([first]);
      setActiveSessionId(first.id);
    }
  }, []);

  // Persist on change
  useEffect(() => {
    if (sessions.length > 0) {
      saveSessions(sessions);
    }
  }, [sessions]);

  const activeSession = sessions.find((s) => s.id === activeSessionId) || null;

  const newChat = useCallback(() => {
    const session = createSession();
    setSessions((prev) => [session, ...prev]);
    setActiveSessionId(session.id);
  }, []);

  const switchChat = useCallback((id: string) => {
    setActiveSessionId(id);
  }, []);

  const deleteChat = useCallback(
    (id: string) => {
      setSessions((prev) => {
        const filtered = prev.filter((s) => s.id !== id);
        if (filtered.length === 0) {
          const fresh = createSession();
          setActiveSessionId(fresh.id);
          return [fresh];
        }
        if (id === activeSessionId) {
          setActiveSessionId(filtered[0].id);
        }
        return filtered;
      });
    },
    [activeSessionId]
  );

  const sendMessage = useCallback(
    async (text: string) => {
      if (!activeSessionId || !text.trim()) return;

      const userMessage: ChatMessage = {
        id: generateId(),
        role: "user",
        content: text,
        timestamp: Date.now(),
      };

      // Add user message and update title if first message
      setSessions((prev) =>
        prev.map((s) => {
          if (s.id !== activeSessionId) return s;
          const title =
            s.messages.length === 0
              ? text.slice(0, 50) + (text.length > 50 ? "..." : "")
              : s.title;
          return { ...s, title, messages: [...s.messages, userMessage] };
        })
      );

      setIsLoading(true);

      try {
        const response = await sendChatMessage(text, activeSessionId);

        const assistantMessage: ChatMessage = {
          id: generateId(),
          role: "assistant",
          content: response.assistant_message.explanation || response.assistant_message.error || "",
          assistant_data: response.assistant_message,
          timestamp: Date.now(),
        };

        setSessions((prev) =>
          prev.map((s) => {
            if (s.id !== activeSessionId) return s;
            return { ...s, messages: [...s.messages, assistantMessage] };
          })
        );
      } catch (err) {
        const errorMessage: ChatMessage = {
          id: generateId(),
          role: "assistant",
          content: `Error: ${err instanceof Error ? err.message : "Failed to get response"}`,
          assistant_data: {
            graphql_query: null,
            raw_result: null,
            table_data: null,
            explanation: null,
            error: err instanceof Error ? err.message : "Failed to get response",
          },
          timestamp: Date.now(),
        };

        setSessions((prev) =>
          prev.map((s) => {
            if (s.id !== activeSessionId) return s;
            return { ...s, messages: [...s.messages, errorMessage] };
          })
        );
      } finally {
        setIsLoading(false);
      }
    },
    [activeSessionId]
  );

  return {
    sessions,
    activeSession,
    isLoading,
    sendMessage,
    newChat,
    switchChat,
    deleteChat,
  };
}
