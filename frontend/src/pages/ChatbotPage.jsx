import { useState } from "react";
import ChatbotWidget from "../components/ChatbotWidget";

function ChatbotPage() {
  const [messages, setMessages] = useState([]);

  return (
    <div className="page-container">
      <div className="page-header">
        <h1>Climate AI Assistant</h1>
        <p>
          Ask questions about climate risks,
          disaster preparedness, weather trends,
          and environmental insights.
        </p>
      </div>

      <ChatbotWidget
        messages={messages}
        setMessages={setMessages}
      />
    </div>
  );
}

export default ChatbotPage;