from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from app.core.state import AgentState

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.3)

def synthesizer_node(state: AgentState):
    print(" Agent 'Synthesizer' is writing the final report...")
    
    # 1. Prepare the context from all analyzed papers
    context_blocks = []
    for data in state["extracted_data"]:
        context_blocks.append(f"SOURCE: {data['source']}\nCONTENT: {data['content']}\n")
    
    full_context = "\n---\n".join(context_blocks)
    
    # 2. Define the writing instructions
    system_prompt = """
    You are a Senior Research Scientist. Your task is to write a high-level technical brief.
    Use Markdown formatting. Include:
    - Executive Summary
    - Key Methodological Trends
    - Critical Findings
    - Bibliography (cite the paper links provided)
    """
    
    user_prompt = f"Topic: {state['topic']}\n\nResearch Data:\n{full_context}"
    
    # 3. Invoke the LLM
    response = llm.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(content=user_prompt)
    ])
    
    return {"final_report": response.content}