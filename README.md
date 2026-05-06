# AI-First CRM HCP Module: Complete Beginner's Guide

## 🎯 What is This Project?

Imagine you're a pharmaceutical sales representative who needs to keep track of all your conversations with doctors and healthcare professionals. Traditionally, you'd have to fill out boring forms with lots of fields. This project changes that completely!

**This is an AI-powered CRM (Customer Relationship Management) system** where you can simply **talk** to a computer like you're chatting with a colleague, and it automatically fills out all the forms for you. No more clicking through fields - just describe what happened in plain English!

### Key Innovation
- **Left side**: A form that automatically fills itself (you can't even type in it!)
- **Right side**: A chat with an AI assistant
- **How it works**: You tell the AI what happened, and it updates the form instantly

---

## 🚀 Quick Start (For Complete Beginners)

### What You'll Need First

**1. Python (The Brain of Your Backend)**
- Python is like the engine of a car - it makes everything run
- Download from: https://python.org (get version 3.8 or higher)
- Think of it as the "thinking" part that processes your requests

**2. Node.js (The Frontend Builder)**
- Node.js is like the tools you use to build a house
- Download from: https://nodejs.org
- It helps create the visual interface you see in the browser

**3. A Database (The Filing Cabinet)**
- You need somewhere to store all the interaction data
- Use either:
  - PostgreSQL (free, professional-grade)
  - MySQL (also free, very popular)
- Think of it as a digital filing cabinet that remembers everything

**4. Groq API Key (The AI Brain)**
- This gives you access to powerful AI models
- Sign up at: https://console.groq.com/
- It's like getting a super-smart assistant to help process your conversations

### Step-by-Step Setup

#### Backend Setup (The Server Side)

1. **Open your terminal/command prompt**
   ```
   # On Windows: Press Win + R, type "cmd", press Enter
   # On Mac: Press Cmd + Space, type "terminal", press Enter
   ```

2. **Navigate to the backend folder**
   ```bash
   cd backend
   ```

3. **Create a virtual environment** (like a clean room for your project)
   ```bash
   python -m venv venv
   ```

4. **Activate the virtual environment**
   ```bash
   # On Windows:
   venv\Scripts\activate

   # On Mac/Linux:
   source venv/bin/activate
   ```
   *You'll know it worked when you see `(venv)` at the start of your command prompt*

5. **Install all the tools you'll need**
   ```bash
   pip install -r requirements.txt
   ```

6. **Create your secret settings file**
   Create a file called `.env` in the `backend` folder with:
   ```
   GROQ_API_KEY=your_actual_groq_api_key_here
   DATABASE_URL=postgresql://username:password@localhost:5432/crm_db
   FRONTEND_ORIGIN=http://localhost:5173
   ```

7. **Start the backend server**
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

#### Frontend Setup (The Visual Side)

1. **Open a new terminal window** (keep the backend running in the first one)

2. **Navigate to the frontend folder**
   ```bash
   cd frontend
   ```

3. **Install the frontend tools**
   ```bash
   npm install
   ```

4. **Start the frontend development server**
   ```bash
   npm run dev
   ```

5. **Open your browser** and go to: `http://localhost:5173`

**🎉 You're done!** Your AI CRM system is now running!

---

## 🧠 Understanding the Technologies (Beginner-Friendly Explanations)

### Backend Technologies

#### What is FastAPI?
**FastAPI** is like a super-efficient waiter in a restaurant:
- It takes orders (requests) from customers (your frontend)
- It knows exactly what to do with each order
- It serves food (responses) incredibly fast
- It automatically creates documentation for all its "menu items" (API endpoints)

**Why FastAPI?** It's one of the fastest web frameworks for Python, perfect for AI applications that need to respond quickly.

#### What is LangGraph?
Imagine you're trying to solve a complex puzzle with multiple steps. **LangGraph** is like a flowchart that guides you through each step automatically.

In this project:
- **Nodes** = Different actions (like "extract information" or "check compliance")
- **Edges** = The paths between actions
- **State** = The current situation (what the user said, what data we have)

**Why LangGraph?** It makes complex AI workflows reliable and easy to understand.

#### What are Large Language Models (LLMs)?
LLMs are like super-smart assistants that can understand and generate human language. In this project:

- **gemma2-9b-it**: Fast and good at extracting information from text
- **llama-3.3-70b-versatile**: Slower but better at complex reasoning tasks

**Think of them as:**
- **gemma2-9b-it**: A quick reader who can scan documents fast
- **llama-3.3-70b-versatile**: A thoughtful analyst who considers many factors

#### What is SQLAlchemy?
**SQLAlchemy** is like a translator between Python (your code) and databases (where data is stored).

**Why not just write SQL directly?**
- SQLAlchemy prevents mistakes
- It works with multiple database types (PostgreSQL, MySQL, etc.)
- It makes your code more secure

### Frontend Technologies

#### What is React?
**React** is like building with LEGO blocks:
- Each component is a LEGO piece
- You can reuse pieces in different places
- When one piece changes, only that piece updates (not the whole building)

In this project:
- `ChatPanel` = The chat interface LEGO piece
- `InteractionForm` = The form display LEGO piece

#### What is Redux?
**Redux** is like a central command center for your app's data:
- All data lives in one place (the "store")
- Components can ask for data they need
- When data changes, components automatically update

**Why Redux?** It prevents confusion when multiple parts of your app need to share data.

#### What is Vite?
**Vite** is like a super-fast builder for your React app:
- It starts instantly (unlike older tools that take forever)
- It only rebuilds what changed
- It makes development much faster

### AI-Specific Technologies

#### What is LangChain?
**LangChain** is like a toolbox for working with AI:
- **Tools**: Pre-built functions for common AI tasks
- **Chains**: Ways to connect multiple AI operations together
- **Agents**: Smart systems that can choose which tools to use

In this project, LangChain provides the "tool" system that our LangGraph agent uses.

#### What is Groq?
**Groq** is like a super-fast computer specifically designed for running AI models:
- Much faster than traditional GPUs for certain tasks
- Cost-effective for running LLMs
- Provides access to multiple open-source AI models

---

## 📁 Project Structure Explained (Every File and Folder)

### Backend Folder (`/backend`)

#### `requirements.txt`
**What it is**: A shopping list of all Python packages needed
**Why it exists**: So anyone can install exactly the same versions you used
**Key packages**:
- `fastapi`: The web framework
- `uvicorn`: The server that runs FastAPI
- `langgraph`: The AI workflow orchestrator
- `langchain-groq`: Connects LangChain to Groq's AI models
- `sqlalchemy`: Database toolkit
- `pydantic`: Data validation

#### `app/` Folder (Main Application Code)

##### `main.py` - The Application Entry Point
```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="AI-First CRM HCP Module")

# CORS allows your frontend to talk to your backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # Your frontend URL
    allow_credentials=True,
    allow_methods=["*"],  # Allow all HTTP methods
    allow_headers=["*"],  # Allow all headers
)

# Include your API routes
app.include_router(interaction_router)
```

**Purpose**: This is where your FastAPI application starts. It's like the main door to your house.

##### `config.py` - Configuration Settings
```python
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    groq_api_key: str          # Your AI model access key
    database_url: str          # Where your data is stored
    frontend_origin: str       # Your frontend website address

settings = Settings()
```

**Purpose**: Keeps all your secret settings (API keys, database passwords) organized and safe.

##### `database.py` - Database Connection
```python
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Create connection to database
engine = create_engine(settings.database_url)

# Create a session factory for database operations
SessionLocal = sessionmaker(bind=engine)

# Base class for all database models
Base = declarative_base()
```

**Purpose**: Sets up the connection between your code and the database.

##### `models.py` - Database Tables
```python
from sqlalchemy import Column, Integer, String, Text, DateTime
from app.database import Base

class Interaction(Base):
    __tablename__ = "interactions"

    id = Column(Integer, primary_key=True)  # Unique identifier
    hcp_name = Column(String(255))           # Doctor's name
    sentiment = Column(String(50))           # Positive/Negative/Neutral
    # ... many more fields
```

**Purpose**: Defines what data structure is stored in your database. Like designing a form that gets saved.

##### `schemas.py` - Data Validation
```python
from pydantic import BaseModel

class InteractionState(BaseModel):
    hcpName: str = ""
    sentiment: str = "Neutral"
    attendees: list[str] = []
    # ... defines expected data structure
```

**Purpose**: Ensures data coming in/out of your API is correct. Like a security guard checking IDs.

#### `agent/` Folder (AI Brain)

##### `graph.py` - AI Workflow Orchestrator
```python
from langgraph.graph import StateGraph

# Define what information flows through our AI system
class AgentState(TypedDict):
    message: str                    # What user said
    current_interaction: dict       # Current form data
    action: str                     # What to do next
    patch: dict                     # Changes to make
    assistant_message: str          # Response to user

# Create the workflow graph
workflow = StateGraph(AgentState)

# Add nodes (steps) to the graph
workflow.add_node("detect_intent", detect_intent)
workflow.add_node("log_interaction_node", log_interaction_node)
# ... more nodes

# Define how nodes connect
workflow.add_edge("detect_intent", "route_action")
```

**Purpose**: Creates the "flowchart" that guides how the AI processes user messages.

##### `prompts.py` - AI Instructions
```python
SYSTEM_PROMPT = """
You are an AI-first CRM assistant for life sciences field representatives.

Your job is to help users log Healthcare Professional interactions.

Important rules:
1. The user should not manually fill the form.
2. You must interpret natural language and update the structured CRM form.
3. Use the right tool based on user intent.
# ... more instructions
"""
```

**Purpose**: Tells the AI how to behave and what rules to follow.

##### `tools.py` - AI Capabilities
This file contains 5+ specialized AI tools:

**1. `classify_intent` Tool**
```python
@tool
def classify_intent(message: str) -> dict:
    # Uses AI to figure out what the user wants to do
    # Returns: "log_interaction", "edit_interaction", etc.
```
**Purpose**: Like a receptionist who directs calls to the right department.

**2. `log_interaction` Tool**
```python
@tool
def log_interaction(message: str) -> dict:
    # Extracts structured data from plain English
    # Input: "Met Dr. Smith, positive meeting about Product X"
    # Output: {"hcpName": "Dr. Smith", "sentiment": "Positive", ...}
```
**Purpose**: Converts human language into structured database fields.

**3. `edit_interaction` Tool**
```python
@tool
def edit_interaction(message: str) -> dict:
    # Only changes specific fields mentioned by user
    # Input: "Actually the name was Dr. Johnson"
    # Output: {"hcpName": "Dr. Johnson"}  # Only this field changes
```
**Purpose**: Allows precise corrections without redoing everything.

**4. `suggest_followups` Tool**
```python
@tool
def suggest_followups(interaction_json: str) -> dict:
    # Generates 3 compliant follow-up suggestions
    # Considers: sentiment, topics discussed, outcomes
```
**Purpose**: Provides smart next-step recommendations.

**5. `summarize_interaction` Tool**
```python
@tool
def summarize_interaction(interaction_json: str) -> dict:
    # Creates 1-2 sentence professional summary
```
**Purpose**: Generates standardized summaries for reports.

**6. `validate_compliance` Tool**
```python
@tool
def validate_compliance(message: str) -> dict:
    # Checks for risky pharmaceutical sales language
    # Flags: unsupported claims, off-label promotion, etc.
```
**Purpose**: Ensures all interactions follow healthcare regulations.

#### `routes/interaction_routes.py` - API Endpoints
```python
@router.post("/api/interactions/chat")
def chat_with_agent(payload: ChatRequest):
    # Process user message through LangGraph agent
    result = crm_agent_graph.invoke({
        "message": payload.message,
        "current_interaction": payload.currentInteraction
    })

    # Return AI response and form updates
    return ChatResponse(
        assistantMessage=result["assistant_message"],
        interactionPatch=result["patch"],
        updatedInteraction=updated_interaction
    )
```

**Purpose**: Defines the "doors" (URLs) that your frontend can knock on to talk to the backend.

### Frontend Folder (`/frontend`)

#### `package.json` - Frontend Dependencies
```json
{
  "dependencies": {
    "@reduxjs/toolkit": "^2.5.0",    // State management
    "axios": "^1.8.4",               // HTTP requests
    "react": "^18.3.1",              // UI framework
    "react-dom": "^18.3.1",          // React rendering
    "react-redux": "^9.2.0"          // Redux integration
  }
}
```

**Purpose**: Lists all the JavaScript libraries needed for the frontend.

#### `src/` Folder (React Application)

##### `main.jsx` - Application Startup
```jsx
import React from "react";
import ReactDOM from "react-dom/client";
import { Provider } from "react-redux";
import { store } from "./store";
import App from "./app.jsx";

ReactDOM.createRoot(document.getElementById("root")).render(
    <React.StrictMode>
        <Provider store={store}>
            <App />
        </Provider>
    </React.StrictMode>
);
```

**Purpose**: Starts the React application and connects it to Redux.

##### `app.jsx` - Main Layout
```jsx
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
```

**Purpose**: Defines the split-screen layout (form on left, chat on right).

##### `api.js` - Backend Communication
```javascript
import axios from "axios";

export const api = axios.create({
    baseURL: "http://localhost:8000"  // Backend server address
});
```

**Purpose**: Sets up HTTP communication with the backend.

##### `store.js` - Redux Store
```javascript
import { configureStore } from "@reduxjs/toolkit";

export const store = configureStore({
    reducer: {
        interaction: interactionReducer,  // Form data
        chat: chatReducer                // Chat messages
    }
});
```

**Purpose**: Creates the central data store for the entire application.

##### `components/InteractionForm.jsx` - The Form Display
```jsx
export default function InteractionForm() {
    const i = useSelector(state => state.interaction);  // Get form data

    return (
        <div className="card">
            <h2>Log HCP Interaction</h2>

            {/* All inputs are read-only - AI fills them! */}
            <div className="field">
                <label>HCP Name</label>
                <input value={i.hcpName} readOnly />
            </div>
            {/* ... more fields */}
        </div>
    );
}
```

**Purpose**: Displays the interaction form that gets filled by AI.

##### `components/ChatPanel.jsx` - The Chat Interface
```jsx
export default function ChatPanel() {
    const [input, setInput] = useState("");  // User typing
    const dispatch = useDispatch();

    const send = async () => {
        // Send message to backend
        const res = await api.post("/api/interactions/chat", {
            message: input,
            currentInteraction: interaction
        });

        // Update form with AI response
        dispatch(mergeInteraction(res.data.updatedInteraction));
    };

    return (
        <div className="chat">
            {/* Display chat messages */}
            {/* Input field and send button */}
        </div>
    );
}
```

**Purpose**: Handles the conversation with the AI assistant.

##### `slices/interactionSlice.js` - Form Data Management
```javascript
const interactionSlice = createSlice({
    name: "interaction",
    initialState: {
        hcpName: "",
        sentiment: "Neutral",
        // ... all form fields
    },
    reducers: {
        mergeInteraction(state, action) {
            // Update form fields from AI
            Object.entries(action.payload).forEach(([key, value]) => {
                if (value !== null && value !== undefined) {
                    state[key] = value;
                }
            });
        }
    }
});
```

**Purpose**: Manages the state of the interaction form.

##### `slices/chatSlice.js` - Chat Message Management
```javascript
const chatSlice = createSlice({
    name: "chat",
    initialState: {
        messages: [{ role: "assistant", content: "Log interaction details here..." }],
        loading: false
    },
    reducers: {
        addMessage(state, action) {
            state.messages.push(action.payload);
        },
        setLoading(state, action) {
            state.loading = action.payload;
        }
    }
});
```

**Purpose**: Manages chat messages and loading states.

##### `styles.css` - Visual Styling
```css
.layout {
    display: grid;
    grid-template-columns: 2fr 1fr;  /* 2:1 ratio split */
    gap: 16px;
}

.card {
    background: white;
    border: 1px solid #dfe3ea;
    border-radius: 12px;
    padding: 16px;
}

.chat-box {
    flex: 1;
    overflow-y: auto;  /* Scrollable chat history */
}
/* ... more styles */
```

**Purpose**: Makes the application look professional and user-friendly.

---

## 🔄 How Everything Works Together (Step-by-Step)

### A Complete User Interaction

1. **User Types**: "Today I met with Dr. Smith and discussed the new medication. The meeting went well and I left some brochures."

2. **Frontend Sends Request**:
   ```javascript
   // ChatPanel.jsx sends to backend
   await api.post("/api/interactions/chat", {
       message: "Today I met with Dr. Smith...",
       currentInteraction: { hcpName: "", sentiment: "Neutral", ... }
   });
   ```

3. **Backend Receives Request**:
   ```python
   # interaction_routes.py
   @router.post("/chat")
   def chat_with_agent(payload: ChatRequest):
       result = crm_agent_graph.invoke({
           "message": payload.message,
           "current_interaction": payload.currentInteraction
       })
   ```

4. **LangGraph Processes Request**:
   ```python
   # graph.py - Intent Detection
   def detect_intent(state):
       result = classify_intent.invoke({"message": state["message"]})
       state["action"] = result["action"]  # "log_interaction"
       return state
   ```

5. **AI Tool Extracts Information**:
   ```python
   # tools.py - log_interaction
   @tool
   def log_interaction(message: str):
       # Uses LLM to extract structured data
       content = llm.invoke(prompt_with_user_message)
       return parse_json_response(content)
   ```

6. **Form Gets Updated**:
   ```python
   # Backend merges AI response with current form
   patch = result["patch"]  # {"hcpName": "Dr. Smith", "sentiment": "Positive"}
   updated_interaction = merge_interaction(current_interaction, patch)
   ```

7. **Frontend Updates Display**:
   ```javascript
   // Redux updates the form
   dispatch(mergeInteraction(updatedInteraction));
   // React automatically re-renders the form with new data
   ```

8. **User Sees Result**: The form on the left fills with extracted information instantly!

---

## 🛠️ Troubleshooting Common Issues

### Backend Issues

**"Module not found" errors**
- Make sure you're in the virtual environment: `venv\Scripts\activate` (Windows)
- Try reinstalling: `pip install -r requirements.txt`

**"Database connection failed"**
- Check your `.env` file has the correct DATABASE_URL
- Make sure PostgreSQL/MySQL is running
- Verify username/password are correct

**"Groq API key invalid"**
- Check your API key in `.env` file
- Make sure you copied the entire key from Groq console
- Verify your Groq account has credits

### Frontend Issues

**"npm install" fails**
- Clear npm cache: `npm cache clean --force`
- Delete `node_modules` folder and `package-lock.json`
- Run `npm install` again

**"Cannot connect to backend"**
- Make sure backend is running on port 8000
- Check that CORS is configured correctly in `main.py`
- Verify the API base URL in `api.js`

**Form not updating**
- Check browser console for JavaScript errors
- Verify Redux state is updating correctly
- Make sure backend is returning valid JSON

### AI Issues

**AI responses are slow**
- This is normal - LLMs take time to process
- Groq is already one of the fastest providers
- Consider implementing response caching for better UX

**AI extracts wrong information**
- Try rephrasing your message more clearly
- Be specific about dates, names, and details
- The AI works best with complete sentences

---

## 📚 Learning Resources

### Python & Backend
- **FastAPI**: https://fastapi.tiangolo.com/tutorial/
- **SQLAlchemy**: https://sqlalchemy.org/tutorial/
- **Pydantic**: https://pydantic-docs.helpmanual.io/

### JavaScript & Frontend
- **React**: https://react.dev/learn/tutorial-tic-tac-toe
- **Redux**: https://redux.js.org/tutorials/essentials/part-1-overview-concepts
- **Axios**: https://axios-http.com/docs/intro

### AI & LangChain
- **LangChain**: https://python.langchain.com/docs/get_started/introduction
- **LangGraph**: https://langchain-ai.github.io/langgraph/
- **Groq**: https://console.groq.com/docs/

### Databases
- **PostgreSQL**: https://www.postgresql.org/docs/current/tutorial.html
- **MySQL**: https://dev.mysql.com/doc/mysql-getting-started/en/

---

## 🔍 Deep Dive: Key Concepts Explained

### What Makes This "AI-First"?

1. **No Manual Form Filling**: Traditional CRMs require clicking through forms. This system is designed so users never touch the form directly.

2. **Natural Language Processing**: The AI understands context, sentiment, and implicit information that humans typically omit.

3. **Intelligent Routing**: The system automatically determines what the user wants to do (log new interaction vs. edit existing vs. get suggestions).

4. **Compliance Automation**: Built-in safety checks prevent regulatory violations automatically.

### Why LangGraph Over Simple Function Calls?

**Simple Approach**: User message → Single AI call → Response

**LangGraph Approach**:
```
User Message → Intent Classification → Route to Specific Tool → Tool Execution → Response Generation → Safety Checks → Final Response
```

**Benefits**:
- **Modular**: Each tool can be updated independently
- **Reliable**: Complex workflows are predictable
- **Debuggable**: You can see exactly what happened at each step
- **Extensible**: Easy to add new tools and capabilities

### Why Redux for State Management?

**Problem**: In React, data flows down through props. When multiple components need the same data, it becomes messy.

**Redux Solution**:
- **Single Source of Truth**: All data lives in one place
- **Predictable Updates**: Actions describe what happened, reducers update state
- **Time Travel Debugging**: You can see exactly how state changed over time

### Why PostgreSQL/MySQL Over Simple Files?

**ACID Compliance**: Ensures data integrity even if the system crashes
**Concurrent Access**: Multiple users can use the system simultaneously
**Query Performance**: Fast searches through thousands of interactions
**Backup & Recovery**: Professional data management features

---

## 🚀 Advanced Topics

### Scaling the System

**Current Setup**: Single server, single database
**Production Setup**:
- Load balancer for multiple servers
- Database replication for high availability
- Redis cache for faster AI responses
- Message queue for handling spikes in usage

### Adding New AI Tools

To add a new capability:

1. **Create the tool function** in `tools.py`:
```python
@tool
def new_tool_name(parameters) -> dict:
    # Tool implementation
    pass
```

2. **Add routing logic** in `graph.py`:
```python
def route_action(state):
    if state["action"] == "new_action":
        return "new_tool_node"
    # ... existing routes
```

3. **Add the node** to the graph:
```python
workflow.add_node("new_tool_node", new_tool_node)
```

### Customizing the AI Behavior

**Modify prompts** in `prompts.py` to change how the AI behaves:
- Add industry-specific terminology
- Include company-specific compliance rules
- Customize response tone and style

### Performance Optimization

**Current bottlenecks**:
- LLM API calls (network latency)
- Database queries for large datasets

**Optimizations**:
- Implement response caching
- Use database indexes for faster queries
- Consider LLM fine-tuning for domain-specific tasks

---

## 🤝 Contributing to This Project

### Development Workflow

1. **Fork the repository** on GitHub
2. **Create a feature branch**: `git checkout -b feature/new-ai-tool`
3. **Make your changes** following the existing code style
4. **Test thoroughly**:
   - Unit tests for individual functions
   - Integration tests for API endpoints
   - Manual testing of the full user flow
5. **Ensure compliance** with pharmaceutical regulations
6. **Submit a pull request** with a clear description

### Code Quality Standards

- **Type hints**: Use Python type hints for better code clarity
- **Docstrings**: Document all functions and classes
- **Error handling**: Implement proper error handling and logging
- **Security**: Never commit API keys or sensitive data

### Testing Strategy

- **Unit Tests**: Test individual tools and functions
- **Integration Tests**: Test API endpoints and workflows
- **E2E Tests**: Test complete user journeys
- **Compliance Tests**: Verify regulatory compliance

---

## 📋 Project Roadmap & Future Enhancements

### Short Term (Next 3 Months)
- [ ] Add user authentication and multi-user support
- [ ] Implement data export functionality (CSV, PDF reports)
- [ ] Add interaction search and filtering
- [ ] Mobile-responsive design improvements

### Medium Term (3-6 Months)
- [ ] Integration with calendar systems (Outlook, Google Calendar)
- [ ] Advanced analytics and reporting dashboard
- [ ] Voice input support for hands-free operation
- [ ] Multi-language support

### Long Term (6+ Months)
- [ ] Machine learning for interaction outcome prediction
- [ ] Integration with HCP databases for verification
- [ ] Advanced compliance monitoring and reporting
- [ ] Team collaboration features

---

## 📞 Support & Community

### Getting Help

1. **Check this README** first - it covers most questions
2. **Review the troubleshooting section** above
3. **Check GitHub Issues** for similar problems
4. **Create a new Issue** if you find a bug

### Common Questions

**Q: Why can't I type in the form fields?**
A: This is intentional! The system is designed so all data entry happens through the AI assistant to ensure consistency and compliance.

**Q: The AI sometimes gets things wrong. What can I do?**
A: Try rephrasing your message more clearly. Be specific about names, dates, and details. The AI works best with complete, well-structured sentences.

**Q: How do I backup my data?**
A: Use your database's backup tools (pg_dump for PostgreSQL, mysqldump for MySQL). The system stores all data in the database.

**Q: Can I use this for other types of interactions, not just HCP?**
A: The system is specifically designed for healthcare compliance. Modifying it for other uses would require careful consideration of regulatory requirements.

---

## 📜 License & Legal Information

This project is proprietary software designed specifically for the AI-First CRM HCP Module demonstration and evaluation purposes.

### Important Legal Notes

- **Healthcare Compliance**: This system includes compliance checks but is not a substitute for professional legal advice
- **Data Privacy**: Ensure compliance with HIPAA, GDPR, and other relevant data protection regulations
- **Pharmaceutical Regulations**: Usage must comply with FDA guidelines and local pharmaceutical sales regulations
- **AI Limitations**: AI-generated content should always be reviewed by qualified professionals

### Warranty Disclaimer

This software is provided "as is" without warranty of any kind. The developers are not responsible for any damages or regulatory violations resulting from its use.

---

**🎯 Remember**: This project demonstrates the power of combining modern AI technologies (LangGraph, LLMs) with traditional web development (React, FastAPI) to create intuitive, compliant business tools. The "AI-first" approach shows how conversational interfaces can replace complex forms while maintaining data quality and regulatory compliance.