import os
import json
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from prompts import TRIAGE_PROMPT

load_dotenv()

def analyze_ticket(ticket_text):
    llm = ChatGroq(
        model="llama-3.1-8b-instant",
        api_key=os.getenv("GROQ_API_KEY"),
        temperature=0.2
    )

    prompt = PromptTemplate(
        input_variables=["ticket"],
        template=TRIAGE_PROMPT
    )

    chain = prompt | llm | StrOutputParser()
    
    response = chain.invoke({"ticket": ticket_text})
    
    # Clean response and parse JSON
    cleaned = response.strip().replace("```json", "").replace("```", "").strip()
    result = json.loads(cleaned)
    
    return result