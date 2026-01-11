import arxiv
from typing import List, Dict

def get_arxiv_papers(query: str, max_results: int = 5) -> List[Dict]:
    """
    Searches arXiv and returns a list of dictionaries containing paper metadata.
    """
    client = arxiv.Client()
    search = arxiv.Search(
        query=query,
        max_results=max_results,
        sort_by=arxiv.SortCriterion.Relevance
    )
    
    results = []
    try:
        for result in client.results(search):
            results.append({
                "id": result.entry_id,
                "title": result.title,
                "summary": result.summary,
                "pdf_url": result.pdf_url,
                "published": result.published.strftime("%Y-%m-%d")
            })
    except Exception as e:
        print(f"Error fetching from arXiv: {e}")
        return []
        
    return results