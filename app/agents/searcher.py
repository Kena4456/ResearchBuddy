from app.core.state import AgentState
from app.tools.search_tool import get_arxiv_papers

def searcher_node(state: AgentState):
    print(f"🔍 Agent 'Searcher' is looking for papers on: {state['topic']}")
    
    # Execute the tool
    raw_papers = get_arxiv_papers(state["topic"])
    
    # Format the links for our state (and console for debugging)
    links = [p["pdf_url"] for p in raw_papers]
    
    # We return the new data to be merged into the AgentState
    return {
        "paper_links": links,
        "extracted_data": raw_papers # Store full metadata for the next agent
    }