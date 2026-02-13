import os
import json
from typing import Annotated, TypedDict, List, Union
from typing_extensions import Required
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()
from langgraph.graph import StateGraph, END
from langchain_core.messages import BaseMessage, HumanMessage, SystemMessage
from pydantic import BaseModel, Field

# --- State Definition ---
class AgentState(TypedDict):
    issue_text: Required[str]
    category: str
    severity: str
    reasoning: str
    relevant_files: List[str]
    is_valid: bool
    rejection_reason: str
    suggested_action: str

# --- LLM Response Schemas ---
class TriageResponse(BaseModel):
    category: str = Field(description="Bug, Feature, Docs, Spam, or Ambiguous")
    severity: str = Field(description="High, Medium, Low, or N/A")
    reasoning: str = Field(description="Explanation of the categorization")
    is_valid: bool = Field(description="True if it's a real actionable issue")
    rejection_reason: str = Field(description="Reason for rejection if is_valid is false")

class ResearchResponse(BaseModel):
    relevant_files: List[str] = Field(description="List of files or folders needing attention")
    suggested_action: str = Field(description="Technical advice or draft fix text")

# --- Meta-Agent Class ---
class ProfessionalMetaAgent:
    def __init__(self, api_key: str):
        self.llm = ChatGroq(
            api_key=api_key,
            model_name="llama-3.1-8b-instant",
            temperature=0,
        )
        self.graph = self._build_graph()

    def _build_graph(self):
        workflow = StateGraph(AgentState)

        # 1. Triage Node (Handles edge cases like Spam, Empty, Huge Logs)
        def triage_node(state: AgentState):
            prompt = (
                "You are an Elite Open Source Maintainer for Aden Hive. "
                "Analyze the incoming Issue. Handle these edge cases:\n"
                "- Empty/Vague (e.g., 'not working'): Mark as Ambiguous.\n"
                "- Spam/Promo: Mark as Invalid.\n"
                "- Massive Stack Trace: Extract the core failure point.\n"
                "- Duplicate symptoms: Note them in reasoning.\n"
                "Issue Text: " + state["issue_text"]
            )
            structured_llm = self.llm.with_structured_output(TriageResponse)
            response = structured_llm.invoke([SystemMessage(content=prompt)])
            
            return {
                "category": response.category,
                "severity": response.severity,
                "reasoning": response.reasoning,
                "is_valid": response.is_valid,
                "rejection_reason": response.rejection_reason
            }

        # 2. Research Node (Only runs if valid)
        def research_node(state: AgentState):
            if not state["is_valid"]:
                return {"relevant_files": [], "suggested_action": state["rejection_reason"]}
            
            prompt = (
                f"Analyze the repository structure based on this triaged issue.\n"
                f"Category: {state['category']}\n"
                f"Reasoning: {state['reasoning']}\n"
                "Recommend specific files and provide a technical draft fix."
            )
            structured_llm = self.llm.with_structured_output(ResearchResponse)
            response = structured_llm.invoke([SystemMessage(content=prompt)])
            
            return {
                "relevant_files": response.relevant_files,
                "suggested_action": response.suggested_action
            }

        # Logic for conditional edges
        def should_continue(state: AgentState):
            if not state["is_valid"]:
                return "end"
            return "continue"

        # Build Graph
        workflow.add_node("triage", triage_node)
        workflow.add_node("research", research_node)

        workflow.set_entry_point("triage")
        workflow.add_conditional_edges(
            "triage",
            should_continue,
            {
                "continue": "research",
                "end": END
            }
        )
        workflow.add_edge("research", END)

        return workflow.compile()

    def run(self, issue_text: str):
        inputs = {"issue_text": issue_text}
        return self.graph.invoke(inputs)

# --- Execution ---
if __name__ == "__main__":
    print("--- Starting Meta-Agent ---")
    API_KEY = os.getenv("GROQ_API_KEY", "YOUR_GROQ_API_KEY_HERE")
    
    agent = ProfessionalMetaAgent(API_KEY)
    
    # Example Edge Case: Empty/Vague Issue
    print("\n--- TEST 1: Ambiguous Issue ---")
    res1 = agent.run("it broken help")
    print(json.dumps(res1, indent=2))

    # Example: Real Technical Issue
    print("\n--- TEST 2: Real Bug ---")
    res2 = agent.run("I get a FileNotFoundError when running setup_mcp.sh in Windows CMD.")
    print(json.dumps(res2, indent=2))
