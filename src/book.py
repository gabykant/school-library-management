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
        print(f'{book["id"]} | {book["title"]} | {book["author"]} | {book["year"]} | {book["publisher"]} | {book["copies"]} exemplaires | {status}')

def add_book(bookshop):
    """
    Cette fonction ajoute un nouveau livre à la bibliothèque. A l'enregistrement du livre, il est marqué comme disponible.
    :param bookshop: Le fichier qui enregistre les livres
    """
    while True:
        isbn = input("Entrez l'ISBN du livre : ")
        if not is_valid_isbn(isbn):
            print("ISBN invalide. Veuillez réessayer.")
            continue
        if any(book["id"] == isbn for book in bookshop):
            print("Cet ISBN existe déjà dans la bibliothèque.")
            return
        break
    
    title = input("Quel est le titre du livre ? : ")
    author = input("Quel est le nom de l'auteur de cet ouvrage ? :")

    # Année de publication
    while True:
        try:
            year = int(input("Année de publication : "))
            if year < 1000 or year > 2026:  # Simple validation d'année. On peut avoir une année de publication supérieure à l'année en cours
                print("Année invalide.")
                continue
            break
        except ValueError:
            print("Veuillez entrer une année valide.")

    # Nombre d'exemplaires
    while True:
        try:
            copies = int(input("Nombre d'exemplaires : "))
            if copies < 1:
                print("Le nombre d'exemplaires doit être au moins 1.")
                continue
            break
        except ValueError:
            print("Veuillez entrer un nombre valide.")
    
    publisher = input("Qui est l'Éditeur du livre ? : ")

    bookshop.append({
        "id": isbn,
        "title": title,
        "author": author,
        "year": year,
        "copies": copies,
        "publisher": publisher,
        "available": True
    })
    print(f'Le livre {title} | {author} | {year} | {publisher} | {copies} exemplaires a été ajouté avec succès.')

def show_books_by_author(book_records, author_name):
    """
    Affiche tous les livres d'un auteur donné.

    :param book_records: Fichier qui enregistre les livres
    :param author_name: Le nom de l'auteur dont on veut afficher les livres
    """
    found = False
    for book in book_records:
        if book["author"].lower() == author_name.lower():
            availability = "Disponible" if book["available"] else "Emprunté"
            print(f"Livre: {book['title']} (ID: {book['id']}) - Auteur: {book['author']} - Éditeur: {book['publisher']} - Année: {book['year']} - Exemplaires: {book['copies']} - Statut: {availability}")
            found = True
    if not found:
        print("Aucun livre trouvé pour cet auteur.")
    
def find_book_by_id(book_records, book_id):
    """
    Recherche un livre par son ID.

    :param book_records: Fichier qui enregistre les livres
    :param book_id: L'ID du livre à rechercher
    :return: Le dictionnaire du livre s'il est trouvé, sinon None
    """
    for book in book_records:
        if book["id"] == book_id:
            return book
    return None

def search_book_by_id(book_records, book_id):
    """
    Recherche et affiche les détails d'un livre par son ID.

    :param book_records: Fichier qui enregistre les livres
    :param book_id: L'ID du livre à rechercher
    """
    book = find_book_by_id(book_records, book_id)
    if book:
        # Afficher les détails du livre
        availability = "Disponible" if book["available"] else "Emprunté"
        print(f"Livre trouvé : {book['title']} (ID: {book['id']}) - Auteur: {book['author']} - Éditeur: {book['publisher']} - Année: {book['year']} - Exemplaires disponibles: {book['copies']} - Statut: {availability}")
    else:
        print(f"Aucun livre trouvé avec cet ID = {book_id}.")

def is_valid_isbn(isbn):
    """
    Valide un ISBN (On va aller sur une base simple: longueur de 10 ou 13 caractères, uniquement des chiffres)
    :param isbn: L'ISBN à valider
    :return: True si valide, False sinon
    """
    # Supprimer les tirets et les espaces
    clean_isbn = isbn.replace("-", "").replace(" ", "")
    return len(clean_isbn) in [10, 13] and clean_isbn.isdigit()
