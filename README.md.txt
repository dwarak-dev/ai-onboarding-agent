AI Banking Onboarding Agent

An AI-powered backend system that automates customer onboarding using LLMs, tool orchestration, and decision logic.

Features
- AI onboarding assistant (LLM-powered)
- Tool-based architecture (MCP-style)
- Document upload (simulated OCR)
- Risk scoring engine
- Automated decision system (Approve / Review / Reject)
- Audit logging for compliance
- Architecture

User → API → AI Agent → Tools → Decision Engine → Response

Tech Stack
-FastAPI (backend)
-OpenAI API (LLM)
-Python (core logic)
-Logging (audit trail)

Endpoints
-POST /chat → interact with AI
-POST /upload-id → upload document
-GET /test-tools → test backend tools

Example Flow
User: "I want to open an account"
AI: "Upload your ID"
User uploads document
System:
Extracts data
Calculates risk
Makes decision

Output Example

- Approved
- Under Review
- Rejected

Key Concepts
-AI Agent Design
-Tool Invocation (MCP-style)
-Explainable Decision Logic
-Backend API Development

How to Run
-pip install -r requirements.txt
-py -m uvicorn main:app --reload

Future Improvements
-Real OCR (image processing)
-Frontend UI
-Database integration
-Advanced fraud detection