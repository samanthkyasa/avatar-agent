import { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import { Button } from "@/components/ui/button";
import { MessageCircle, ArrowRight } from "lucide-react";

const Index = () => {
  const navigate = useNavigate();
  const [isVisible, setIsVisible] = useState(false);

  useEffect(() => {
    setIsVisible(true);
  }, []);

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 via-purple-900 to-slate-900 flex items-center justify-center">
      {/* 3D Background Elements */}
      <div className="absolute inset-0">
        {/* Floating geometric shapes */}
        <div className="absolute top-20 left-20 w-32 h-32 bg-gradient-to-r from-blue-500/20 to-purple-500/20 rounded-full animate-pulse"></div>
        <div className="absolute top-40 right-32 w-24 h-24 bg-gradient-to-r from-cyan-500/20 to-blue-500/20 rounded-full animate-bounce"></div>
        <div className="absolute bottom-32 left-32 w-40 h-40 bg-gradient-to-r from-purple-500/20 to-pink-500/20 rounded-full animate-pulse"></div>
        <div className="absolute bottom-20 right-20 w-28 h-28 bg-gradient-to-r from-green-500/20 to-cyan-500/20 rounded-full animate-bounce"></div>
        
        {/* Floating particles */}
        {Array.from({ length: 30 }).map((_, i) => (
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

      {/* Main Content */}
      <div className={`relative z-10 text-center text-white px-6 max-w-4xl mx-auto ${
        isVisible ? "animate-fade-in" : "opacity-0"
      }`}>
        <h1 className="text-6xl md:text-8xl font-bold mb-6">
          TEKISHO INFOTECH
        </h1>
        <p className="text-2xl md:text-3xl mb-8 text-white/90">
          AI-Powered Avatar Assistant
        </p>
        <p className="text-lg md:text-xl mb-12 text-white/70 max-w-2xl mx-auto">
          Experience the future of AI interaction with our intelligent avatar system. 
          Chat with our AI assistant in a beautiful 3D environment.
        </p>
        
        <div className="flex flex-col sm:flex-row gap-4 justify-center">
          <Button 
            variant="default" 
            size="xl"
            className="bg-gradient-to-r from-blue-600 to-purple-600 hover:from-blue-700 hover:to-purple-700 text-white px-8 py-4 text-lg font-semibold rounded-full shadow-2xl hover:shadow-blue-500/25 transition-all duration-300 hover:scale-105"
            onClick={() => navigate('/avatar-chat')}
          >
            <MessageCircle className="mr-2 h-6 w-6" />
            Start Chat with AI Avatar
            <ArrowRight className="ml-2 h-6 w-6" />
          </Button>
        </div>

        {/* Features */}
        <div className="mt-16 grid md:grid-cols-3 gap-8 max-w-4xl mx-auto">
          <div className="bg-white/10 backdrop-blur-sm rounded-lg p-6 border border-white/20">
            <MessageCircle className="h-12 w-12 text-blue-400 mx-auto mb-4" />
            <h3 className="text-xl font-semibold mb-2">AI Conversation</h3>
            <p className="text-white/70">Natural language processing with intelligent responses</p>
          </div>
          
          <div className="bg-white/10 backdrop-blur-sm rounded-lg p-6 border border-white/20">
            <div className="h-12 w-12 bg-gradient-to-r from-blue-400 to-purple-400 rounded-full mx-auto mb-4 flex items-center justify-center">
              <span className="text-white font-bold">3D</span>
            </div>
            <h3 className="text-xl font-semibold mb-2">3D Environment</h3>
            <p className="text-white/70">Immersive 3D background with smooth animations</p>
          </div>
          
          <div className="bg-white/10 backdrop-blur-sm rounded-lg p-6 border border-white/20">
            <div className="h-12 w-12 bg-gradient-to-r from-green-400 to-cyan-400 rounded-full mx-auto mb-4 flex items-center justify-center">
              <span className="text-white font-bold">⚡</span>
            </div>
            <h3 className="text-xl font-semibold mb-2">Real-time</h3>
            <p className="text-white/70">Instant responses and smooth transitions</p>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Index;