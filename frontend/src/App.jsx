import { useState, useRef, useEffect } from "react";
import axios from "axios";
import { Send, Bot, User, FileText, Calculator } from "lucide-react";
import "./App.css";

const API_URL = "http://localhost:8000/chat";

function App() {
  const [messages, setMessages] = useState([
    {
      role: "assistant",
      content: "Hello! I am your Financial AI Assistant. Ask me about Invoices, Tax Rules, or ITR Generation.",
      intent: "WELCOME"
    },
  ]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);
  const messagesEndRef = useRef(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const sendMessage = async () => {
    if (!input.trim()) return;

    const userMessage = { role: "user", content: input };
    setMessages((prev) => [...prev, userMessage]);
    setInput("");
    setLoading(true);

    try {
      const response = await axios.post(API_URL, { query: userMessage.content });
      const { intent, response: botResponse, data } = response.data;

      const botMessage = {
        role: "assistant",
        content: botResponse,
        intent: intent,
        data: data
      };
      setMessages((prev) => [...prev, botMessage]);
    } catch (error) {
      console.error("API Error:", error);
      const errorMsg = error.response 
        ? `Server Error: ${error.response.status} - ${JSON.stringify(error.response.data)}` 
        : `Network Error: ${error.message}`;
        
      setMessages((prev) => [
        ...prev,
        { role: "assistant", content: errorMsg, intent: "ERROR" },
      ]);
    } finally {
      setLoading(false);
    }
  };

  const handleKeyPress = (e) => {
    if (e.key === "Enter") sendMessage();
  };

  return (
    <div className="app-container">
      <header className="header">
        <h1>🤖 Financial Intelligence System</h1>
      </header>

      <div className="chat-window">
        {messages.map((msg, index) => (
          <div key={index} className={`message ${msg.role}`}>
            <div className="avatar">
              {msg.role === "assistant" ? <Bot size={24} /> : <User size={24} />}
            </div>
            <div className="content">
              {msg.intent && msg.intent !== "WELCOME" && msg.intent !== "ERROR" && (
                 <div className="intent-badge">{msg.intent}</div>
              )}
              <div className="text">{msg.content}</div>
              
              {/* Structured Data Handling */}
              {msg.data && msg.intent === "INVOICE_QUERY" && Array.isArray(msg.data) && (
                <div className="data-table">
                  <table>
                    <thead>
                      <tr>
                        {Object.keys(msg.data[0]).map((key) => (
                          <th key={key}>{key.replace(/_/g, " ").toUpperCase()}</th>
                        ))}
                      </tr>
                    </thead>
                    <tbody>
                      {msg.data.map((row, idx) => (
                        <tr key={idx}>
                          {Object.values(row).map((val, i) => (
                            <td key={i}>{String(val)}</td>
                          ))}
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              )}

              {msg.data && msg.intent === "TAX_RULE_QUERY" && Array.isArray(msg.data) && (
                 <ul className="rule-list">
                    {msg.data.map((rule, idx) => (
                       <li key={idx}>{rule}</li>
                    ))}
                 </ul>
              )}

              {msg.data && msg.intent === "ITR_GENERATION" && (
                <div className="itr-card">
                   <div className="itr-header">
                      <FileText size={20} /> Tax Return (Generated)
                   </div>
                   <pre>{JSON.stringify(msg.data, null, 2)}</pre>
                </div>
              )}
            </div>
          </div>
        ))}
        {loading && (
          <div className="message assistant">
             <div className="avatar"><Bot size={24} /></div>
             <div className="content typing">Thinking...</div>
          </div>
        )}
        <div ref={messagesEndRef} />
      </div>

      <div className="input-area">
        <input
          type="text"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyPress={handleKeyPress}
          placeholder="Ask about invoices, tax rules..."
          disabled={loading}
        />
        <button onClick={sendMessage} disabled={loading}>
          <Send size={20} />
        </button>
      </div>
    </div>
  );
}

export default App;
