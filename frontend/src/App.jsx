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

  // Helper to render nested JSON cleanly
  const renderJSON = (data) => {
    if (data === null || data === undefined) return "N/A";
    
    if (Array.isArray(data)) {
      if (data.length === 0) return "[]";
      // If array of objects, try to make it look like a list/grid
      if (typeof data[0] === 'object') {
         return (
           <div className="nested-list">
             {data.map((item, i) => (
               <div key={i} className="nested-item">
                 {renderJSON(item)}
               </div>
             ))}
           </div>
         );
      }
      return `[${data.join(", ")}]`;
    }

    if (typeof data === 'object') {
       return (
         <div className="nested-obj">
            {Object.entries(data).map(([k, v]) => (
               <div key={k} className="nested-row">
                  <span className="nested-key">{k.replace(/_/g, " ")}: </span>
                  <span className="nested-val">{renderJSON(v)}</span>
               </div>
            ))}
         </div>
       );
    }

    return String(data);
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
                 <div className="tax-rules-container">
                    {msg.data.map((ruleStr, idx) => {
                      // Parse "Category: <cat>\n<json>"
                      let category = "General";
                      let content = ruleStr;
                      let ruleData = null;

                      if (ruleStr.includes("Category:")) {
                        const parts = ruleStr.split("\n");
                        category = parts[0].replace("Category:", "").trim();
                        content = parts.slice(1).join("\n");
                      }

                      try {
                        ruleData = JSON.parse(content);
                      } catch (e) {
                        console.error("Failed to parse tax rule JSON", e);
                      }

                      return (
                        <div key={idx} className="tax-rule-card">
                           <div className="tax-rule-header">
                              <span className="rule-id">{ruleData?.rule_id || "Rule"}</span>
                              <span className="rule-category">{category}</span>
                           </div>
                           
                           <div className="tax-rule-body">
                              {ruleData ? (
                                <>
                                  <div className="rule-description">{ruleData.description}</div>
                                  <div className="rule-meta">
                                    {Object.entries(ruleData).map(([key, val]) => {
                                      if (["rule_id", "description", "regime_type"].includes(key)) return null;
                                      return (
                                        <div key={key} className="meta-row">
                                          <span className="meta-key">{key.replace(/_/g, " ")}:</span>
                                          <span className="meta-val">
                                            {renderJSON(val)}
                                          </span>
                                        </div>
                                      );
                                    })}
                                  </div>
                                </>
                              ) : (
                                <div className="rule-text">{content}</div>
                              )}
                           </div>
                        </div>
                      );
                    })}
                 </div>
              )}

              {msg.data && msg.intent === "ITR_GENERATION" && (
                <div className="itr-card">
                   <div className="itr-header">
                      <Calculator size={20} /> 
                      <span>Tax Return: {msg.data.taxpayer} ({msg.data.assessment_year})</span>
                   </div>
                   
                   <div className="itr-details">
                      <div className="itr-row">
                        <span className="label">Gross Income:</span>
                        <span className="value">${msg.data.computation.gross_total_income?.toLocaleString()}</span>
                      </div>
                      <div className="itr-row">
                        <span className="label">Deductions:</span>
                        <span className="value">-${msg.data.computation.deductions?.toLocaleString()}</span>
                      </div>
                      <div className="itr-row total">
                        <span className="label">Taxable Income:</span>
                        <span className="value">${msg.data.computation.taxable_income?.toLocaleString()}</span>
                      </div>
                      <div className="itr-divider"></div>
                      <div className="itr-row">
                        <span className="label">Tax Rate:</span>
                        <span className="value">{msg.data.computation.tax_rate_applied}</span>
                      </div>
                      <div className="itr-row highlight">
                        <span className="label">Tax Liability:</span>
                        <span className="value">${msg.data.computation.tax_liability?.toLocaleString()}</span>
                      </div>
                   </div>

                   {msg.data.notes && (
                     <div className="itr-notes">
                        <strong>Note:</strong> {msg.data.notes}
                     </div>
                   )}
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
