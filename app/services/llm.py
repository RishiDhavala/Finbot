from langchain_google_genai import ChatGoogleGenerativeAI


planner_llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)

security_llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)

reasoning_llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-pro",
    temperature=0
)

responder_llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)