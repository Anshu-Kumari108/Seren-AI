export interface ChatMessage {
  id?: number;
  clientId?: string;
  role: "user" | "assistant";
  content: string;
  timestamp: Date;
  metadata?: {
    technique: string;
    goal: string;
    progress: any[];
    analysis?: {
      emotionalState: string;
      themes: string[];
      riskLevel: number;
      recommendedApproach: string;
      progressIndicators: string[];
    };
  };
}

export interface ChatSession {
  sessionId: string;
  messages: ChatMessage[];
  createdAt: Date;
  updatedAt: Date;
}

export interface ApiResponse {
  message: string;
  response?: string;
  analysis?: {
    emotionalState: string;
    themes: string[];
    riskLevel: number;
    recommendedApproach: string;
    progressIndicators: string[];
  };
  metadata?: {
    technique: string;
    goal: string;
    progress: any[];
  };
}

const API_BASE = "http://localhost:8000/api";

const getAuthHeaders = (): Record<string, string> => {
  const headers: Record<string, string> = {
    "Content-Type": "application/json",
  };

  if (typeof window !== "undefined") {
    const token = localStorage.getItem("token");
    if (token) {
      headers.Authorization = `Bearer ${token}`;
    }
  }

  return headers;
};

const handleApiError = async (response: Response) => {
  if (!response.ok) {
    const errorData = await response.json().catch(() => ({}));

    const message =
      errorData.detail || errorData.message || `HTTP error ${response.status}`;

    if (response.status === 401) {
      throw new Error("Please log in again.");
    }

    throw new Error(message);
  }
};

const mapMessage = (msg: any): ChatMessage => ({
  id: msg.id,
  role: msg.role || msg.sender,
  content: msg.content,
  timestamp: new Date(
    msg.timestamp || msg.created_at || Date.now()
  ),
  metadata: msg.metadata,
});
const mapSession = (session: any): ChatSession => ({
  sessionId: String(session.id ?? session.session_id ?? session.sessionId),
  messages: (session.messages || []).map(mapMessage),
  createdAt: new Date(session.created_at || session.createdAt || Date.now()),
  updatedAt: new Date(session.updated_at || session.updatedAt || Date.now()),
});

export const createChatSession = async (): Promise<string> => {
  const response = await fetch(`${API_BASE}/chat/sessions`, {
    method: "POST",
    headers: getAuthHeaders(),
    body: JSON.stringify({ title: "New Chat" }),
  });

  await handleApiError(response);

  const data = await response.json();
  return String(data.id ?? data.session_id ?? data.sessionId);
};

export const sendChatMessage = async (
  sessionId: string,
  message: string,
): Promise<ApiResponse> => {
  const response = await fetch(`${API_BASE}/messages/chat`, {
    method: "POST",
    headers: getAuthHeaders(),
    body: JSON.stringify({
      session_id: Number(sessionId),
      content: message,
    }),
  });

  await handleApiError(response);

  const data = await response.json();

  return {
    message: data.user_message || message,
    response: data.ai_response || data.response || data.content,
    analysis: data.analysis,
    metadata: data.metadata,
  };
};

export const getChatHistory = async (
  sessionId: string,
): Promise<ChatMessage[]> => {
  const response = await fetch(`${API_BASE}/messages/${sessionId}`, {
    headers: getAuthHeaders(),
  });

  await handleApiError(response);

  const data = await response.json();
  const messages = Array.isArray(data) ? data : data.messages || [];

  return messages.map(mapMessage);
};

export const getAllChatSessions = async (): Promise<ChatSession[]> => {
  const response = await fetch(`${API_BASE}/chat/sessions`, {
    headers: getAuthHeaders(),
  });

  await handleApiError(response);

  const data = await response.json();
  const sessions = Array.isArray(data) ? data : data.sessions || [];

  return sessions.map(mapSession);
};

export const getChatSession = async (
  sessionId: string,
): Promise<ChatSession> => {
  const sessions = await getAllChatSessions();
  const session = sessions.find((item) => item.sessionId === sessionId);

  if (!session) {
    throw new Error("Chat session not found.");
  }

  const messages = await getChatHistory(sessionId);

  return { ...session, messages };
};
