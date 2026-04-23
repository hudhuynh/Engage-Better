import { useState, useRef, useEffect } from "react";
import { MessageSquare } from "lucide-react";
import ChatMessage from "./ChatMessage";
import ChatInput from "./ChatInput";

interface Message {
  id: string;
  content: string;
  role: "user" | "bot";
  timestamp: Date;
}

const WELCOME_MESSAGE: Message = {
  id: "welcome",
  content: "Welcome to Engage Better. How can I help you search Engage today?",
  role: "bot",
  timestamp: new Date(),
};

const ChatWrapper = () => {
  const [messages, setMessages] = useState<Message[]>([WELCOME_MESSAGE]);
  const [isTyping, setIsTyping] = useState(false);
  const scrollRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    scrollRef.current?.scrollTo({ top: scrollRef.current.scrollHeight, behavior: "smooth" });
  }, [messages, isTyping]);

  const handleSend = (content: string) => {
    const userMsg: Message = {
      id: crypto.randomUUID(),
      content,
      role: "user",
      timestamp: new Date(),
    };
    setMessages((prev) => [...prev, userMsg]);
    setIsTyping(true);

    fetch("http://localhost:8000/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message: content }),
    })
      .then((res) => res.json())
      .then((data) => {
        const botMsg: Message = {
          id: crypto.randomUUID(),
          content: data.reply,
          role: "bot",
          timestamp: new Date(),
        };
        setMessages((prev) => [...prev, botMsg]);
        setIsTyping(false);
      })
      .catch(() => {
        const errMsg: Message = {
          id: crypto.randomUUID(),
          content: "Sorry, I couldn't connect to the server. Please try again.",
          role: "bot",
          timestamp: new Date(),
        };
        setMessages((prev) => [...prev, errMsg]);
        setIsTyping(false);
      });
  };

  return (
    <div className="flex flex-col h-screen w-full bg-background">
      {/* Header */}
      <header className="flex items-center gap-3 px-5 py-4 bg-primary text-primary-foreground shadow-md">
        <div className="flex items-center justify-center h-10 w-10 rounded-full bg-accent">
          <MessageSquare className="h-5 w-5 text-accent-foreground" />
        </div>
        <div>
          <h1 className="text-lg font-bold tracking-tight">Engage Better</h1>
          <p className="text-xs opacity-70">Engage powered with AI</p>
        </div>
      </header>

      {/* Messages */}
      <div ref={scrollRef} className="flex-1 overflow-y-auto px-4 py-6 space-y-1">
        {messages.map((msg) => (
          <ChatMessage key={msg.id} {...msg} />
        ))}
        {isTyping && (
          <div className="flex items-center gap-1 pl-2 pb-2">
            <span className="h-2 w-2 rounded-full bg-muted-foreground animate-bounce [animation-delay:0ms]" />
            <span className="h-2 w-2 rounded-full bg-muted-foreground animate-bounce [animation-delay:150ms]" />
            <span className="h-2 w-2 rounded-full bg-muted-foreground animate-bounce [animation-delay:300ms]" />
          </div>
        )}
      </div>

      {/* Input */}
      <ChatInput onSend={handleSend} disabled={isTyping} />
    </div>
  );
};

export default ChatWrapper;