"use client";

import { useChat } from "@/hooks/useChat";
import Sidebar from "@/components/Sidebar";
import ChatWindow from "@/components/ChatWindow";

export default function Home() {
  const {
    sessions,
    activeSession,
    isLoading,
    sendMessage,
    newChat,
    switchChat,
    deleteChat,
  } = useChat();

  return (
    <div className="flex h-screen">
      <Sidebar
        sessions={sessions}
        activeSessionId={activeSession?.id || null}
        onNewChat={newChat}
        onSwitchChat={switchChat}
        onDeleteChat={deleteChat}
      />
      <main className="flex flex-1 flex-col bg-gray-800">
        <ChatWindow
          messages={activeSession?.messages || []}
          onSend={sendMessage}
          isLoading={isLoading}
        />
      </main>
    </div>
  );
}
