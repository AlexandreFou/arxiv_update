
# On importe la fonction de recherche depuis arxiv_client.py.
from arxiv_client import search_papers
from models import Paper
from graph import graph

# Récupération des articles arXiv
arxiv_results = search_papers()

# Conversion des résultats en objets Paper
papers = [
    Paper(
        title=paper.title,
        abstract=paper.summary,
    )
    for paper in arxiv_results
]

result = graph.invoke({
    "papers": papers
})

print(result)