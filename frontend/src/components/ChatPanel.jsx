import React, { useState } from "react";
import { useDispatch, useSelector } from "react-redux";
import { api } from "../api";
import { addMessage, setLoading } from "../slices/chatSlice";
import { mergeInteraction } from "../slices/interactionSlice";

export default function ChatPanel() {
    const [input, setInput] = useState("");
    const dispatch = useDispatch();
    const interaction = useSelector((s) => s.interaction);
    const { messages, loading } = useSelector((s) => s.chat);

    const send = async () => {
        if (!input.trim()) return;
        dispatch(addMessage({ role: "user", content: input }));
        dispatch(setLoading(true));

        try {
            const res = await api.post("/api/interactions/chat", {
                message: input,
                currentInteraction: interaction
            });

            dispatch(mergeInteraction(res.data.updatedInteraction));
            dispatch(addMessage({ role: "assistant", content: res.data.assistantMessage }));
        } catch (e) {
            dispatch(addMessage({ role: "assistant", content: "Failed to process request." }));
        } finally {
            setInput("");
            dispatch(setLoading(false));
        }
    };

    return (
        <div className="card chat">
            <h3>AI Assistant</h3>
            <div className="chat-box">
                {messages.map((m, idx) => (
                    <div key={idx} className={`bubble ${m.role}`}>{m.content}</div>
                ))}
            </div>
            <div className="chat-input-row">
                <input
                    placeholder='Describe interaction...'
                    value={input}
                    onChange={(e) => setInput(e.target.value)}
                    onKeyDown={(e) => e.key === "Enter" && send()}
                />
                <button onClick={send} disabled={loading}>{loading ? "..." : "Log"}</button>
            </div>
        </div>
    );
}