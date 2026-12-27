from langchain_core.prompts import ChatPromptTemplate

from app.llm.client import groq
from app.llm.prompts import SYSTEM_PROMPT, USER_PROMPT

ALLOWED_CATEGORIES = {"Early Blight", "Late Blight", "Healthy"}


def generate_explanation(category: str, confidence: float) -> str:
    if category not in ALLOWED_CATEGORIES:
        raise ValueError("Unsupported potato disease category.")

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", SYSTEM_PROMPT),
            ("human", USER_PROMPT),
        ]
    )
    chain = prompt | groq()
    response = chain.invoke(
        {"category": category, "confidence": confidence}
    )
    return str(response.content)
