
# On importe la fonction de recherche depuis arxiv_client.py.
from arxiv_client import search_papers


def main():
    """
    Fonction principale de notre application.
    """

    # Récupération des articles depuis arXiv.
    papers = search_papers()

    # Parcours des articles récupérés.
    for paper in papers:

        # Affichage des informations principales.
        print("\n" + "=" * 70)

        print("TITRE :", paper.title)

        print("DATE DE PUBLICATION :", paper.published)

        print("AUTEURS :", ", ".join(
            author.name for author in paper.authors
        ))

        print("\nRÉSUMÉ :")
        print(paper.summary)

        print("\nLIEN PDF :", paper.pdf_url)

        print("=" * 70)


# Cette condition vérifie si le fichier est exécuté directement.
# Elle évite de lancer automatiquement main() si ce fichier
# est importé depuis un autre module.
if __name__ == "__main__":
    main()
