import React from "react";
import { useSelector } from "react-redux";

export default function InteractionForm() {
    const i = useSelector((s) => s.interaction);

    return (
        <div className="card">
            <h2>Log HCP Interaction</h2>
            <h3>Interaction Details</h3>

            <div className="field"><label>HCP Name</label><input value={i.hcpName} readOnly /></div>
            <div className="field"><label>Interaction Type</label><input value={i.interactionType} readOnly /></div>
            <div className="field"><label>Date</label><input value={i.date} readOnly /></div>
            <div className="field"><label>Time</label><input value={i.time} readOnly /></div>
            <div className="field"><label>Attendees</label><textarea value={i.attendees.join(", ")} readOnly /></div>
            <div className="field"><label>Topics Discussed</label><textarea value={i.topicsDiscussed} readOnly /></div>
            <div className="field"><label>Materials Shared</label><textarea value={i.materialsShared.join(", ")} readOnly /></div>
            <div className="field"><label>Samples Distributed</label><textarea value={i.samplesDistributed.join(", ")} readOnly /></div>
            <div className="field"><label>Observed Sentiment</label><input value={i.sentiment} readOnly /></div>
            <div className="field"><label>Outcomes</label><textarea value={i.outcomes} readOnly /></div>
            <div className="field"><label>Follow-up Actions</label><textarea value={i.followUpActions} readOnly /></div>
            <div className="field"><label>AI Suggested Follow-ups</label><textarea value={i.suggestedFollowups.join("\n")} readOnly /></div>
            <div className="field"><label>Compliance Status</label><input value={i.complianceStatus} readOnly /></div>
            <div className="field"><label>Compliance Warnings</label><textarea value={i.complianceWarnings.join("\n")} readOnly /></div>
            <div className="field"><label>Summary</label><textarea value={i.summary} readOnly /></div>
        </div>
    );
}