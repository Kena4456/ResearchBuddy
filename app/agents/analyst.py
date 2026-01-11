from app.core.state import AgentState
from app.tools.pdf_parser import download_and_parse_pdf
from app.tools.vector_store import create_local_rag_index

def analyst_node(state: AgentState):
    print(" Agent 'Analyst' is performing Deep RAG indexing...")
    
    all_relevant_contexts = []
    
    for link in state["paper_links"][:2]:
        raw_text = download_and_parse_pdf(link)
        if raw_text:
            # Create a unique ID for this paper's index
            paper_id = link.split("/")[-1].replace(".", "_")
            
            # Index the paper and retrieve chunks based on the user's original topic
            retriever = create_local_rag_index(raw_text, paper_id)
            relevant_docs = retriever.invoke(state["topic"])
            
            # Combine the best 3 chunks found in this paper
            combined_context = "\n".join([doc.page_content for doc in relevant_docs])
            all_relevant_contexts.append({
                "source": link, 
                "content": combined_context
            })
            
    return {"extracted_data": all_relevant_contexts}