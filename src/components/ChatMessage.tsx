import { cn } from "../lib/utils";

interface ChatMessageProps {
  content: string;
  role: "user" | "bot";
  timestamp: Date;
}

const ChatMessage = ({ content, role, timestamp }: ChatMessageProps) => {
  const isUser = role === "user";

  return (
    <div className={cn("flex w-full mb-4", isUser ? "justify-end" : "justify-start")}>
      <div className={cn("max-w-[75%] px-4 py-3 rounded-2xl shadow-sm", 
        isUser 
          ? "bg-chat-user text-chat-user-fg rounded-br-md" 
          : "bg-chat-bot text-chat-bot-fg rounded-bl-md"
      )}>
        <p className="text-sm leading-relaxed whitespace-pre-wrap">{content}</p>
        <span className={cn("block text-[10px] mt-1 opacity-60", isUser ? "text-right" : "text-left")}>
          {timestamp.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" })}
        </span>
      </div>
    </div>
  );
};

export default ChatMessage;
