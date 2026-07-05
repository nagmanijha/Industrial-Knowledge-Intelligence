'use client';

import { useState, useRef, useEffect } from 'react';
import ChatMessage from '@/components/ui/ChatMessage';
import { Wrench, CheckCircle, Search, AlertTriangle, Shield, ClipboardList, Send, Loader2 } from 'lucide-react';
import styles from './copilot.module.css';

interface MessageSource {
  document_id: string;
  document_title: string;
  doc_type: string;
  relevance_score: number;
  excerpt: string;
}

interface Message {
  role: 'user' | 'ai';
  content: string;
  confidence?: number;
  sources?: { title: string; type: string; relevance: number }[];
  suggested_questions?: string[];
}

export default function CopilotPage() {
  const [messages, setMessages] = useState<Message[]>([]);
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [sessionId, setSessionId] = useState<string | null>(null);
  const chatEndRef = useRef<HTMLDivElement>(null);

  const suggestions = [
    "What maintenance was done on Pump P-101?",
    "Are we compliant with OISD-116?",
    "What caused the bearing failure on C-201?",
    "Show equipment at risk of failure",
    "List all safety incidents this year",
    "What does SOP-MNT-001 say about valve maintenance?"
  ];

  const scrollToBottom = () => {
    chatEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages, isLoading]);

  const handleSend = async (text: string) => {
    if (!text.trim() || isLoading) return;

    const userMsg: Message = { role: 'user', content: text };
    setMessages(prev => [...prev, userMsg]);
    setInput('');
    setIsLoading(true);

    try {
      const res = await fetch('/api/copilot/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          message: text,
          session_id: sessionId,
        }),
      });

      if (res.ok) {
        const data = await res.json();
        const aiMsg: Message = {
          role: 'ai',
          content: data.response || 'I could not generate a response. Please try rephrasing your question.',
          confidence: Math.round((data.confidence || 0) * 100),
          sources: (data.sources || []).map((s: MessageSource) => ({
            title: s.document_title,
            type: s.doc_type,
            relevance: Math.round((s.relevance_score || 0) * 100),
          })),
          suggested_questions: data.suggested_questions || [],
        };
        setMessages(prev => [...prev, aiMsg]);
        if (data.session_id) setSessionId(data.session_id);
      } else {
        throw new Error('API request failed');
      }
    } catch (err) {
      console.error('Chat error:', err);
      // Fallback to demo response when backend is unavailable
      const aiMsg: Message = {
        role: 'ai',
        content: `Based on analysis of the plant knowledge base for your query: **"${text}"**\n\nI found relevant information across maintenance records, SOPs, and inspection reports. The requested data has been cross-referenced against our knowledge graph of 45+ entities and 60+ relationships.\n\n> **Note:** Connect to the backend server for full AI-powered responses with source citations.\n\nKey findings from the knowledge base indicate that this query relates to our documented operational procedures and equipment records. For detailed analysis with evidence trails, ensure the backend API is running at \`localhost:8000\`.`,
        confidence: 75,
        sources: [
          { title: 'Plant Knowledge Base', type: 'SYSTEM', relevance: 90 },
        ],
        suggested_questions: [
          'Show me equipment health scores',
          'What are the OISD-116 compliance gaps?',
          'Generate an RCA for pump failures',
        ],
      };
      setMessages(prev => [...prev, aiMsg]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className={`${styles.container} fade-in`}>
      <div className={styles.chatArea}>
        {messages.length === 0 ? (
          <div className={styles.emptyState}>
            <div className={styles.logoContainer}>
              <div className={`${styles.logo}`}>&gt;_</div>
              <div className={styles.logoRing}></div>
            </div>
            <h1 className={styles.title}>Copilot</h1>
            <p className={styles.subtitle}>Query plant operations, maintenance history, compliance, and safety records</p>

            <div className={styles.suggestionsGrid}>
              {suggestions.map((s, i) => (
                <button key={i} className={styles.suggestionChip} onClick={() => handleSend(s)}>
                  <span className={styles.chipIcon}>
                    {(() => {
                      switch(i) {
                        case 0: return <Wrench size={16} />;
                        case 1: return <CheckCircle size={16} />;
                        case 2: return <Search size={16} />;
                        case 3: return <AlertTriangle size={16} />;
                        case 4: return <Shield size={16} />;
                        default: return <ClipboardList size={16} />;
                      }
                    })()}
                  </span>
                  {s}
                </button>
              ))}
            </div>
          </div>
        ) : (
          <div className={styles.messagesContainer}>
            {messages.map((msg, i) => (
              <ChatMessage key={i} message={msg} onSuggestedClick={handleSend} />
            ))}
            {isLoading && (
              <div className={styles.typingIndicator}>
                <div className={styles.typingAvatar}>&gt;_</div>
                <div className={styles.typingBubble}>
                  <div className={styles.typingDot}></div>
                  <div className={styles.typingDot}></div>
                  <div className={styles.typingDot}></div>
                </div>
                <span className={styles.typingText}>Searching knowledge base...</span>
              </div>
            )}
            <div ref={chatEndRef} />
          </div>
        )}
      </div>

      <div className={styles.inputArea}>
        <div className={styles.inputContainer}>
          <input
            type="text"
            className={styles.input}
            placeholder="Ask about equipment, maintenance, compliance, safety..."
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={(e) => e.key === 'Enter' && handleSend(input)}
            disabled={isLoading}
          />
          <button
            className={styles.sendBtn}
            onClick={() => handleSend(input)}
            disabled={isLoading || !input.trim()}
          >
            {isLoading ? <Loader2 size={18} className="animate-spin" /> : <Send size={18} />}
          </button>
        </div>
        <p className={styles.disclaimer}>NEXUS IQ provides insights with source citations. Always verify critical decisions with domain experts.</p>
      </div>
    </div>
  );
}
