import { useState, useEffect, useRef } from "react";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Card, CardContent } from "@/components/ui/card";
import { MessageCircle, Send, Mic, MicOff, Phone, PhoneOff } from "lucide-react";
import LiveKitWidget from "@/components/ai_avatar/LiveKitWidget";

interface Message {
  id: string;
  type: 'user' | 'avatar';
  text: string;
  timestamp: Date;
}

const AvatarChat = () => {
  const [isChatActive, setIsChatActive] = useState(false);
  const [messages, setMessages] = useState<Message[]>([]);
  const [inputMessage, setInputMessage] = useState("");
  const [isConnecting, setIsConnecting] = useState(false);
  const [showSupport, setShowSupport] = useState(false);
  const messagesEndRef = useRef<HTMLDivElement>(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleChatNow = () => {
    setIsConnecting(true);
    setShowSupport(true);
    
    // Simulate connection delay
    setTimeout(() => {
      setIsChatActive(true);
      setIsConnecting(false);
      
      // Add welcome message
      const welcomeMessage: Message = {
        id: Date.now().toString(),
        type: 'avatar',
        text: "Hi! My name is Aria, I'm your Tekisho AI assistant. How can I help you today?",
        timestamp: new Date()
      };
      setMessages([welcomeMessage]);
    }, 2000);
  };

  const handleSendMessage = () => {
    if (!inputMessage.trim()) return;

    const userMessage: Message = {
      id: Date.now().toString(),
      type: 'user',
      text: inputMessage,
      timestamp: new Date()
    };

    setMessages(prev => [...prev, userMessage]);
    setInputMessage("");

    // Simulate avatar response
    setTimeout(() => {
      const avatarResponse: Message = {
        id: (Date.now() + 1).toString(),
        type: 'avatar',
        text: "Thank you for your message. I'm here to assist you with any questions or tasks you might have.",
        timestamp: new Date()
      };
      setMessages(prev => [...prev, avatarResponse]);
    }, 1000);
  };

  const handleKeyPress = (e: React.KeyboardEvent) => {
    if (e.key === 'Enter') {
      handleSendMessage();
    }
  };

  return (
    <div className="min-h-screen relative overflow-hidden">
      {/* 3D Background */}
      <div className="absolute inset-0 bg-gradient-to-br from-slate-900 via-purple-900 to-slate-900">
        {/* Animated 3D Elements */}
        <div className="absolute inset-0">
          {/* Floating geometric shapes */}
          <div className="absolute top-20 left-20 w-32 h-32 bg-gradient-to-r from-blue-500/20 to-purple-500/20 rounded-full animate-pulse"></div>
          <div className="absolute top-40 right-32 w-24 h-24 bg-gradient-to-r from-cyan-500/20 to-blue-500/20 rounded-full animate-bounce"></div>
          <div className="absolute bottom-32 left-32 w-40 h-40 bg-gradient-to-r from-purple-500/20 to-pink-500/20 rounded-full animate-pulse"></div>
          <div className="absolute bottom-20 right-20 w-28 h-28 bg-gradient-to-r from-green-500/20 to-cyan-500/20 rounded-full animate-bounce"></div>
          
          {/* 3D Grid Pattern */}
          <div className="absolute inset-0 opacity-10">
            <div className="grid grid-cols-12 grid-rows-8 h-full w-full">
              {Array.from({ length: 96 }).map((_, i) => (
                <div
                  key={i}
                  className="border border-white/10 hover:border-white/30 transition-colors duration-300"
                  style={{
                    transform: `translateZ(${Math.random() * 100}px) rotateX(${Math.random() * 360}deg) rotateY(${Math.random() * 360}deg)`,
                  }}
                ></div>
              ))}
            </div>
          </div>

          {/* Floating particles */}
          {Array.from({ length: 50 }).map((_, i) => (
            <div
              key={i}
              className="absolute w-1 h-1 bg-white/30 rounded-full animate-ping"
              style={{
                left: `${Math.random() * 100}%`,
                top: `${Math.random() * 100}%`,
                animationDelay: `${Math.random() * 3}s`,
                animationDuration: `${2 + Math.random() * 3}s`,
              }}
            ></div>
          ))}
        </div>
      </div>

      {/* Main Content */}
      <div className="relative z-10 min-h-screen flex">
        {/* Avatar Section */}
        <div className={`transition-all duration-1000 ease-in-out ${
          isChatActive 
            ? 'w-1/2 flex items-center justify-center' 
            : 'w-full flex items-center justify-center'
        }`}>
          {!isChatActive ? (
            // Initial State - Centered Avatar
            <div className="text-center">
              <div className="mb-8">
                <h1 className="text-6xl font-bold text-white mb-4">
                  TEKISHO INFOTECH
                </h1>
                <p className="text-xl text-white/80 mb-12">
                  AI-Powered Solutions for the Future
                </p>
              </div>
              
              <div className="relative">
                {/* Avatar Placeholder */}
                <div className="w-80 h-80 mx-auto bg-gradient-to-br from-blue-500/20 to-purple-500/20 rounded-full border-4 border-white/30 flex items-center justify-center backdrop-blur-sm">
                  <div className="text-center text-white">
                    <div className="w-32 h-32 mx-auto mb-4 bg-gradient-to-br from-blue-400 to-purple-400 rounded-full flex items-center justify-center">
                      <MessageCircle className="w-16 h-16 text-white" />
                    </div>
                    <p className="text-lg font-semibold">Avatar will be here</p>
                  </div>
                </div>
                
                {/* Chat Now Button */}
                <Button
                  onClick={handleChatNow}
                  disabled={isConnecting}
                  className="mt-8 px-8 py-4 text-lg font-semibold bg-gradient-to-r from-blue-600 to-purple-600 hover:from-blue-700 hover:to-purple-700 text-white rounded-full shadow-2xl hover:shadow-blue-500/25 transition-all duration-300 hover:scale-105"
                >
                  {isConnecting ? "Connecting..." : "CHAT NOW"}
                </Button>
              </div>
            </div>
          ) : (
            // Active State - Avatar on Left
            <div className="w-full h-full flex flex-col items-center justify-center p-8">
              <div className="w-64 h-64 bg-gradient-to-br from-blue-500/20 to-purple-500/20 rounded-full border-4 border-white/30 flex items-center justify-center backdrop-blur-sm">
                <div className="text-center text-white">
                  <div className="w-24 h-24 mx-auto mb-4 bg-gradient-to-br from-blue-400 to-purple-400 rounded-full flex items-center justify-center">
                    <MessageCircle className="w-12 h-12 text-white" />
                  </div>
                  <p className="text-sm font-semibold">AI Assistant</p>
                </div>
              </div>
              
              {/* Connection Status */}
              <div className="mt-4 flex items-center space-x-2 text-green-400">
                <div className="w-2 h-2 bg-green-400 rounded-full animate-pulse"></div>
                <span className="text-sm">Connected</span>
              </div>
            </div>
          )}
        </div>

        {/* Chat Section - Only visible when chat is active */}
        {isChatActive && (
          <div className="w-1/2 h-screen flex flex-col bg-black/20 backdrop-blur-sm border-l border-white/20">
            <div className="flex-1 flex flex-col">
              {/* Chat Header */}
              <div className="p-6 border-b border-white/20">
                <h2 className="text-2xl font-bold text-white">AI Assistant Chat</h2>
                <p className="text-white/70">Conversation transcripts</p>
              </div>

              {/* Messages Area */}
              <div className="flex-1 overflow-y-auto p-6 space-y-4">
                {messages.map((message) => (
                  <div
                    key={message.id}
                    className={`flex ${message.type === 'user' ? 'justify-end' : 'justify-start'}`}
                  >
                    <div
                      className={`max-w-xs lg:max-w-md px-4 py-2 rounded-lg ${
                        message.type === 'user'
                          ? 'bg-gradient-to-r from-blue-600 to-purple-600 text-white'
                          : 'bg-white/10 text-white backdrop-blur-sm'
                      }`}
                    >
                      <div className="text-sm font-medium mb-1">
                        {message.type === 'user' ? 'You' : 'Aria'}
                      </div>
                      <div className="text-sm">{message.text}</div>
                      <div className="text-xs opacity-70 mt-1">
                        {message.timestamp.toLocaleTimeString()}
                      </div>
                    </div>
                  </div>
                ))}
                <div ref={messagesEndRef} />
              </div>

              {/* Message Input */}
              <div className="p-6 border-t border-white/20">
                <div className="flex space-x-2">
                  <Input
                    value={inputMessage}
                    onChange={(e) => setInputMessage(e.target.value)}
                    onKeyPress={handleKeyPress}
                    placeholder="Send message here..."
                    className="flex-1 bg-white/10 border-white/20 text-white placeholder-white/50 focus:border-blue-500"
                  />
                  <Button
                    onClick={handleSendMessage}
                    disabled={!inputMessage.trim()}
                    className="bg-gradient-to-r from-blue-600 to-purple-600 hover:from-blue-700 hover:to-purple-700"
                  >
                    <Send className="w-4 h-4" />
                  </Button>
                </div>
              </div>
            </div>
          </div>
        )}
      </div>

      {/* LiveKit Widget - Hidden but available for real voice chat */}
      {showSupport && (
        <div className="fixed inset-0 z-50 pointer-events-none">
          <div className="pointer-events-auto">
            <LiveKitWidget setShowSupport={setShowSupport} />
          </div>
        </div>
      )}
    </div>
  );
};

export default AvatarChat;

