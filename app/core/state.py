from typing import Annotated, List, TypedDict, Union
import operator

class AgentState(TypedDict):
    # The user's research question
    topic: str
    
    # Annotated with operator.add so new links are appended, not overwritten
    paper_links: Annotated[List[str], operator.add]
    
    # Storage for the RAG results
    extracted_data: Annotated[List[dict], operator.add]
    
    # The final Markdown report
    final_report: str
    
    # HITL flag for the UI
    needs_revision: bool
