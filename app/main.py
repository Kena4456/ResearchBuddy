import os
import uuid
from dotenv import load_dotenv
load_dotenv()
from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import InMemorySaver
# The Command object is the 2026 standard for resuming graphs
from langgraph.types import Command 

from app.core.state import AgentState
from app.agents.searcher import searcher_node
from app.agents.analyst import analyst_node
from app.agents.synthesizer import synthesizer_node

load_dotenv()

class ScholarFlow:
    def __init__(self):
        self.memory = InMemorySaver()
        self.workflow = self._build_graph()
        # Compile with the critical interrupt point
        self.app = self.workflow.compile(
            checkpointer=self.memory, 
            interrupt_after=["searcher"] 
        )

    def _build_graph(self):
        builder = StateGraph(AgentState)
        builder.add_node("searcher", searcher_node)
        builder.add_node("analyst", analyst_node)
        builder.add_node("synthesizer", synthesizer_node)

        builder.set_entry_point("searcher")
        builder.add_edge("searcher", "analyst")
        builder.add_edge("analyst", "synthesizer")
        builder.add_edge("synthesizer", END)
        return builder

    def run(self, topic: str):
        thread_id = str(uuid.uuid4())
        config = {"configurable": {"thread_id": thread_id}}
        
        # --- INITIAL RUN (Stops after searcher) ---
        print(f" Starting Scholar-Flow | Thread: {thread_id}")
        initial_input = {"topic": topic, "paper_links": [], "extracted_data": []}
        
        # Start streaming the graph
        for event in self.app.stream(initial_input, config, stream_mode="values"):
            pass # We let the nodes print their own status
        
        # Check current state after interrupt
        snapshot = self.app.get_state(config)
        papers = snapshot.values.get("paper_links", [])
        
        print(f"\n PAUSED: Searcher found {len(papers)} papers.")
        for i, link in enumerate(papers, 1):
            print(f"  {i}. {link}")
            
        confirm = input("\nProceed to Analysis? (y/n): ").lower()
        
        if confirm == 'y':
            print("▶️ Resuming workflow...")
            # Command(resume=True) tells the graph to continue from the breakpoint
            final_state = self.app.invoke(Command(resume=True), config=config)
            
            print("\n" + "="*50)
            print(" FINAL REPORT GENERATED")
            print("="*50)
            print(final_state["final_report"])
        else:
            print(" Research terminated by user.")

if __name__ == "__main__":
    assistant = ScholarFlow()
    assistant.run("Advances in Agentic RAG 2026")