
import arxiv

# On importe les paramètres depuis config.py.
# Cela évite de les écrire directement dans notre fonction.
from config import ARXIV_QUERY, MAX_RESULTS


def search_papers():
    """
    Recherche les articles scientifiques sur arXiv
    en fonction des paramètres définis dans config.py.

    Returns:
        Un générateur contenant les articles trouvés.
    """

    # Création du client qui communique avec l'API arXiv.
    client = arxiv.Client()

    # Définition des critères de recherche.
    search = arxiv.Search(
        query=ARXIV_QUERY,

        # Nombre maximum de résultats souhaités.
        max_results=MAX_RESULTS,

        # On trie les résultats par date de soumission,
        # du plus récent au plus ancien.
        sort_by=arxiv.SortCriterion.SubmittedDate
    )

    # Exécution de la recherche.
    # client.results() retourne un générateur :
    # les articles sont récupérés progressivement,
    # plutôt que tous chargés immédiatement en mémoire.
    papers = client.results(search)

    return papers
