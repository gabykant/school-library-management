
def show_books(bookshop):
    """
    Cette fonction affiche tous les livres disponibles dans la bibliothèque.

    :param bookshop: Le fichier qui affiche tous les livres
    """
    if not bookshop:
        print("Il n'y a aucun livre dans la bibliothèque")
        return
    for book in bookshop:
        status = "Disponible" if book["available"] else "Emprunté"
        print(f'{book["id"]} | {book["title"]} | {book["author"]} | {status}')

def add_book(bookshop):
    """
    Cette fonction ajoute un nouveau livre à la bibliothèque. A l'enregistrement du livre, il est marqué comme disponible.

    :param bookshop: Le fichier qui enregistre les livres
    """
    book_id = len(bookshop) + 1 # L'ID du livre est généré automatiquement en fonction du nombre de livres existants.
    title = input("Quel est le titre du livre ? : ")
    author = input("Quel est le nom de l'auteur de cet ouvrage ? :")
    bookshop.append({
        "id": book_id,
        "title": title,
        "author": author,
        "available": True
    })
