export interface TableData {
  columns: string[];
  rows: (string | number | null)[][];
}

export interface AssistantMessage {
  graphql_query: string | null;
  raw_result: Record<string, unknown> | null;
  table_data: TableData | null;
  explanation: string | null;
  error: string | null;
}

export interface ChatApiResponse {
  conversation_id: string;
  user_message: string;
  assistant_message: AssistantMessage;
}

export interface ChatMessage {
  id: string;
  role: "user" | "assistant";
  content: string;
  assistant_data?: AssistantMessage;
  timestamp: number;
}

export interface ChatSession {
  id: string;
  title: string;
  messages: ChatMessage[];
  created_at: number;
}
