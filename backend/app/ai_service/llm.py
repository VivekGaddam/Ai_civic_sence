from app.ai_service.prompts import INTAKE_PROMPT


async def analyze_complaint_with_llm(message: str) -> dict:
    # Placeholder for OpenAI/Gemini integration.
    return {
        "provider": "none",
        "prompt_used": INTAKE_PROMPT.strip(),
        "analysis": f"LLM integration pending for: {message[:100]}",
    }
