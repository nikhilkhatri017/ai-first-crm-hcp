import React from "react";
import InteractionForm from "./components/InteractionForm";
import ChatPanel from "./components/ChatPanel";

export default function App() {
    return (
        <div className="layout">
            <div className="left-panel">
                <InteractionForm />
            </div>
            <div className="right-panel">
                <ChatPanel />
            </div>
        </div>
    );
}