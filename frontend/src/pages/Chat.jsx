import React, { useState, useEffect, useRef } from 'react';
import { useNavigate } from 'react-router-dom';
import { sendChatMessage } from '../services/api';
import { Send, Loader2, User, Sparkles } from 'lucide-react';

const Chat = () => {
  const navigate = useNavigate();
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const [birthData, setBirthData] = useState(null);
  const messagesEndRef = useRef(null);

  useEffect(() => {
    const storedData = localStorage.getItem('birthData');
    if (!storedData) {
      navigate('/birth-data');
      return;
    }
    setBirthData(JSON.parse(storedData));
    
    // Initial greeting
    setMessages([
      {
        role: 'assistant',
        content: `Namaste. I am RatnaGuru. I have reviewed your chart for Ascendant and planetary dignities. How may I guide you on your gemstone journey today?`
      }
    ]);
  }, [navigate]);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages]);

  const handleSend = async (e) => {
    e.preventDefault();
    if (!input.trim() || !birthData) return;

    const userMessage = input.trim();
    setInput('');
    
    // Add user message to UI
    const newMessages = [...messages, { role: 'user', content: userMessage }];
    setMessages(newMessages);
    setLoading(true);

    try {
      // API expects conversation_history without the current message (it adds it)
      // or we can pass the whole history. Let's pass history up to previous message
      const historyForApi = messages.map(m => ({ role: m.role, content: m.content }));
      
      const response = await sendChatMessage({
        message: userMessage,
        birth_data: birthData,
        conversation_history: historyForApi
      });

      setMessages(response.conversation_history);
    } catch (err) {
      console.error(err);
      setMessages(prev => [
        ...prev, 
        { role: 'assistant', content: 'Apologies, I am unable to connect to the cosmos right now. Please try again later.' }
      ]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="max-w-3xl mx-auto h-[calc(100vh-10rem)] flex flex-col">
      <div className="bg-surface border border-gray-100 rounded-t-2xl p-4 flex items-center space-x-3 shadow-sm z-10">
        <div className="w-10 h-10 bg-accent/10 rounded-full flex items-center justify-center">
          <Sparkles className="w-5 h-5 text-accent" />
        </div>
        <div>
          <h2 className="font-bold text-primary">RatnaGuru AI</h2>
          <p className="text-xs text-secondary">Vedic Gemstone Expert</p>
        </div>
      </div>
      
      <div className="flex-1 bg-gray-50 border-x border-gray-100 overflow-y-auto p-4 space-y-4">
        {messages.map((msg, idx) => (
          <div key={idx} className={`flex ${msg.role === 'user' ? 'justify-end' : 'justify-start'}`}>
            <div className={`flex max-w-[80%] ${msg.role === 'user' ? 'flex-row-reverse' : 'flex-row'}`}>
              <div className={`flex-shrink-0 w-8 h-8 rounded-full flex items-center justify-center ${msg.role === 'user' ? 'bg-slate-200 ml-3' : 'bg-primary mr-3'}`}>
                {msg.role === 'user' ? <User className="w-4 h-4 text-slate-600" /> : <Sparkles className="w-4 h-4 text-accent" />}
              </div>
              <div className={`p-4 rounded-2xl text-sm leading-relaxed shadow-sm ${
                msg.role === 'user' 
                  ? 'bg-primary text-white rounded-tr-none' 
                  : 'bg-white border border-gray-100 text-secondary rounded-tl-none'
              }`}>
                {msg.content}
              </div>
            </div>
          </div>
        ))}
        {loading && (
          <div className="flex justify-start">
            <div className="flex flex-row">
              <div className="flex-shrink-0 w-8 h-8 rounded-full bg-primary mr-3 flex items-center justify-center">
                <Sparkles className="w-4 h-4 text-accent" />
              </div>
              <div className="p-4 rounded-2xl bg-white border border-gray-100 rounded-tl-none flex items-center space-x-2">
                <div className="w-2 h-2 bg-gray-300 rounded-full animate-bounce"></div>
                <div className="w-2 h-2 bg-gray-300 rounded-full animate-bounce" style={{ animationDelay: '0.2s' }}></div>
                <div className="w-2 h-2 bg-gray-300 rounded-full animate-bounce" style={{ animationDelay: '0.4s' }}></div>
              </div>
            </div>
          </div>
        )}
        <div ref={messagesEndRef} />
      </div>

      <div className="bg-surface border border-gray-100 rounded-b-2xl p-4 shadow-sm">
        <form onSubmit={handleSend} className="flex space-x-2">
          <input
            type="text"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder="Ask about your gemstone recommendations..."
            disabled={loading}
            className="flex-1 bg-gray-50 border border-gray-200 rounded-full px-6 py-3 focus:outline-none focus:ring-2 focus:ring-accent focus:bg-white transition-colors"
          />
          <button
            type="submit"
            disabled={loading || !input.trim()}
            className="bg-primary hover:bg-slate-800 text-white p-3 rounded-full transition-colors disabled:opacity-50 disabled:cursor-not-allowed flex items-center justify-center"
          >
            <Send className="w-5 h-5" />
          </button>
        </form>
      </div>
    </div>
  );
};

export default Chat;
