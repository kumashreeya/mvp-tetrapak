"use client";

import { ChatMessage as ChatMessageType } from "@/lib/types";
import GraphQLViewer from "./GraphQLViewer";
import DataTable from "./DataTable";
import ExplanationCard from "./ExplanationCard";

interface ChatMessageProps {
  message: ChatMessageType;
}

export default function ChatMessage({ message }: ChatMessageProps) {
  if (message.role === "user") {
    return (
      <div className="flex justify-end mb-4">
        <div className="max-w-2xl rounded-2xl rounded-br-sm bg-blue-600 px-4 py-3 text-white">
          {message.content}
        </div>
      </div>
    );
  }

  const data = message.assistant_data;

  // Error state
  if (data?.error && !data?.explanation) {
    return (
      <div className="flex justify-start mb-4">
        <div className="max-w-3xl rounded-2xl rounded-bl-sm bg-gray-700 px-4 py-3">
          <div className="text-red-400">{data.error}</div>
          {data.graphql_query && <GraphQLViewer query={data.graphql_query} />}
        </div>
      </div>
    );
  }

  return (
    <div className="flex justify-start mb-4">
      <div className="max-w-3xl rounded-2xl rounded-bl-sm bg-gray-700 px-4 py-3">
        {data?.explanation && <ExplanationCard text={data.explanation} />}
        {data?.graphql_query && <GraphQLViewer query={data.graphql_query} />}
        {data?.table_data && <DataTable data={data.table_data} />}
        {!data && <div className="text-gray-200">{message.content}</div>}
      </div>
    </div>
  );
}
