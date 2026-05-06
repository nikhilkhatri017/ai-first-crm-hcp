import { createSlice } from "@reduxjs/toolkit";

const initialState = {
    hcpName: "",
    interactionType: "Meeting",
    date: "",
    time: "",
    attendees: [],
    topicsDiscussed: "",
    materialsShared: [],
    samplesDistributed: [],
    sentiment: "Neutral",
    outcomes: "",
    followUpActions: "",
    suggestedFollowups: [],
    complianceStatus: "",
    complianceWarnings: [],
    summary: "",
    rawNotes: ""
};

const interactionSlice = createSlice({
    name: "interaction",
    initialState,
    reducers: {
        mergeInteraction(state, action) {
            Object.entries(action.payload).forEach(([k, v]) => {
                if (v !== null && v !== undefined) state[k] = v;
            });
        },
        resetInteraction() {
            return initialState;
        }
    }
});

export const { mergeInteraction, resetInteraction } = interactionSlice.actions;
export default interactionSlice.reducer;