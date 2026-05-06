from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
from openai import OpenAI
from tools import extract_id_info, risk_score, create_account
import os
import logging

logging.basicConfig(
    filename="onboarding.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

app = FastAPI()

# Initialize LLM
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Request model
class ChatRequest(BaseModel):
    message: str


# LLM function
def ask_llm(user_message: str):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a banking onboarding assistant."},
            {"role": "user", "content": user_message}
        ]
    )
    return response.choices[0].message.content


# AGENT
def onboarding_agent(user_message: str):
    msg = user_message.lower()

    if "account" in msg:
        logging.info(f"User intent: open account | message={user_message}")
        return "Great! Please upload your ID (passport or driver’s license) to continue."

    if "passport" in msg or "driver" in msg or "id" in msg:
        extracted = extract_id_info(user_message)
        risk, reasons = risk_score(extracted)

        logging.info(f"Extracted: {extracted}")
        logging.info(f"Risk: {risk} | Reasons: {reasons}")

        if risk < 0.3:
            account = create_account(extracted)
            decision = "APPROVED"

            logging.info(f"Decision: {decision} | account_id={account['account_id']}")

            return f"✅ Approved | Account: {account['account_id']}"

        elif risk < 0.7:
            decision = "REVIEW"

            logging.info(f"Decision: {decision}")

            return f"⚠️ Under Review | Risk: {risk}"

        else:
            decision = "REJECTED"

            logging.info(f"Decision: {decision}")

            return f"❌ Rejected | Risk: {risk}"

    return ask_llm(user_message)


# ======================
# ROUTES
# ======================

@app.get("/")
def home():
    return {"message": "AI Onboarding API is running 🚀"}


@app.post("/chat")
def chat(req: ChatRequest):
    reply = onboarding_agent(req.message)
    return {"reply": reply}


@app.get("/test-tools")
def test_tools():
    data = extract_id_info("sample passport text")
    risk = risk_score(data)
    account = create_account(data)

    return {
        "extracted": data,
        "risk": risk,
        "account": account
    }


@app.post("/upload-id")
async def upload_id(file: UploadFile = File(...)):
    content = await file.read()

    # simulated OCR
    text = content.decode("utf-8", errors="ignore")

    result = onboarding_agent(text)

    return {
        "filename": file.filename,
        "extracted_text": text,
        "result": result
    }