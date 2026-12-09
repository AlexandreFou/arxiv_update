from models import Paper
from typing import TypedDict, List
from langchain_core.prompts import ChatPromptTemplate
from langgraph.graph import StateGraph, START, END

import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.8-flash",
    google_api_key=os.getenv("GEMINI_API_KEY"),
    temperature=0
)

class GraphState(TypedDict): 
    papers: List[Paper]

def translated_node(GraphState) :
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a professional translator. Translate the following text from English to French."),
        ("human", "{text}")
    ])

    chain = prompt | llm

    for paper in GraphState["papers"] :
        response = chain.invoke({"text": paper.abstract})
        paper.translated_abstract = response.text

    return GraphState

graph_builder = StateGraph(GraphState)

graph_builder.add_node("translated_node", translated_node)

graph_builder.add_edge(START, "translated_node")
graph_builder.add_edge("translated_node", END)

graph = graph_builder.compile()




