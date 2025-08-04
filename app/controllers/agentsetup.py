from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import AnyMessage, SystemMessage, HumanMessage, AIMessage, ChatMessage
from langgraph.checkpoint.sqlite import SqliteSaver

from typing import TypedDict, Annotated, List
from langchain_core.pydantic_v1 import BaseModel

import os
import sqlite3
import operator
from dotenv import load_dotenv


class AgentState(TypedDict):
    task: str
    lnode: str
    plan: str
    draft: str
    critique: str
    content: List[str]
    queries: List[str]
    revision_number: int
    max_revisions: int
    count: Annotated[int, operator.add]
    
class Queries(BaseModel):
    queries: List[str]



# Build the graph
def build_graph():
    #graph = StateGraph(name="agent-graph")
    #builder = StateGraph(AgentState, memory=memory)
    builder = StateGraph(AgentState)
    PLAN_PROMPT = """You are an expert writer tasked with writing a high level outline of an essay. \
Write such an outline for the user provided topic. Give an outline of the essay along with any relevant notes \
or instructions for the sections."""
    
    RESEARCH_PLAN_PROMPT = """You are a researcher charged with providing information that can \
be used when writing the following essay. Generate a list of search queries that will gather \
any relevant information. Only generate 3 queries max."""

    def plan_node(state: AgentState):
        #messages = [
        #    SystemMessage(content=PLAN_PROMPT), 
        #    HumanMessage(content=state['task'])
        #]
        # Mock response
        response = "This is a mock response"
        #response = model.invoke(messages)
        return {"plan": response, "lnode": "planner", "count": 1}
    
    def research_plan_node(state: AgentState):
        #queries = model.with_structured_output(Queries).invoke([
        #    SystemMessage(content=RESEARCH_PLAN_PROMPT),
        #    HumanMessage(content=state['task'])
        #])
        # Mock response
        #queries = ["This is a mock response"]
        content = state['content'] or []
        #for q in queries.queries:
        #    response = tavily.search(query=q, max_results=2)
        #    for r in response['results']:
        #        content.append(r['content'])
        # Mock response
        content.append(["This is a mock response"])
        return {"content": content, "lnode": "research_plan", "count": 1}
    
    builder.add_node("planner", plan_node)
    builder.add_node("research_plan", research_plan_node)
    builder.set_entry_point("planner")
    builder.add_edge("planner", "research_plan")
    builder.add_edge("research_plan", END)
    memory = SqliteSaver(conn=sqlite3.connect(":memory:", check_same_thread=False))
    

    return builder.compile(checkpointer=memory, interrupt_after=["planner", "research_plan"])
