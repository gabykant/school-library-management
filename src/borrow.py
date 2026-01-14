from datetime import datetime, timedelta

def borrow_book(borrow_records, book_records, student_records, book_id, student_id):
    """
    Cette fonction gère l'emprunt d'un livre par un étudiant.
    
    :param borrow_records: Fichier qui enregistre les emprunts de livres
    :param book_records: Fichier qui enregistre les livres
    :param student_records: Fichier qui enregistre les étudiants
    :param book_id: L'ID du livre à emprunter
    :param student_id: Matricule de l'étudiant qui emprunte le livre
    """
    # Vérifier si le livre est disponible
    # Ici on ouvre le fichier des livres et on le parcours à la cherche du livre dont l'ID est book_id
    book = next((b for b in book_records if b["id"] == book_id), None)
    if not book: # Si le livre dont l'ID est book_id n'existe pas, on sort de la fonction
        print("Le livre n'est pas disponible pour l'emprunt.")
        return
    
    # Vérifier s'il y a des copies disponibles
    if book["copies"] <= 0:
        print("Aucun exemplaire disponible pour l'emprunt.")
        return

    # Vérifier si l'étudiant existe
    student = next((s for s in student_records if s["id"] == student_id), None)
    if not student:
        print("L'étudiant n'existe pas.")
        return
    
    # Vérifier si l'étudiant a déjà emprunté ce livre et ne l'a pas encore retourné
    existing_borrow = next((br for br in borrow_records if br["book_id"] == book_id and br["student_id"] == student_id and not br["return_back"]), None)
    if existing_borrow:
        print("L'étudiant a déjà emprunté ce livre et ne l'a pas encore retourné.")
        return
    
    # Vérifier que l'étudiant n'a pas dépassé le nombre maximum d'emprunts autorisés (par exemple, 3 livres)
    student_borrows = [br for br in borrow_records if br["student_id"] == student_id and not br["return_back"]]
    if len(student_borrows) >= 3:
        print("L'étudiant a atteint le nombre maximum d'emprunts autorisés.")
        return
    
    # Enregistrer l'emprunt
    borrow_date = datetime.now()
    return_date = borrow_date + timedelta(days=7)  # Durée d'emprunt de 7 jours. Ici nous avons appliqué une règle de gestion simple. le livre doit être retourné dans un délai de 7 jours.
    borrow_records.append({
        "book_id": book_id,
        "student_id": student_id,
        "borrow_date": borrow_date.strftime("%Y-%m-%d"),
        "return_date": return_date.strftime("%Y-%m-%d"),
        "return_back": False
    })

    # Mettre à jour la disponibilité du livre. Une fois le livre emprunté, on met à jour son statut dans le fichier des livres pour indiquer qu'il n'est plus disponible.
    # book["available"] = False
    book["copies"] -= 1
    print(f"Le livre '{book['title']}' a été emprunté par l'étudiant {student_id}. Exemplaires restants: {book['copies']}")

def return_book(borrow_records, book_records, book_id, student_id):
    """
    Cette fonction gère le retour d'un livre emprunté par un étudiant.
    
    :param borrow_records: Fichier qui enregistre les emprunts de livres
    :param book_records: Fichier qui enregistre les livres
    :param book_id: L'ID du livre à retourner
    :param student_id: Matricule de l'étudiant qui retourne le livre
    """
    # Trouver l'enregistrement d'emprunt correspondant
    borrow_record = next((br for br in borrow_records if br["book_id"] == book_id and br["student_id"] == student_id and not br["return_back"]), None)
    if not borrow_record:
        print("Aucun enregistrement d'emprunt trouvé pour ce livre et cet étudiant.")
        return

    # Mettre à jour l'enregistrement d'emprunt pour indiquer que le livre a été retourné
    borrow_record["return_back"] = True

    # Mettre à jour la disponibilité du livre une fois qu'il est retourné
    book = next((b for b in book_records if b["id"] == book_id), None)
    if book:
        book["copies"] += 1
        # print(f"Le livre '{book['title']}' a été retourné par l'étudiant {student_id}.")
        print(f"Le livre '{book['title']}' a été retourné par l'étudiant {student_id}. Exemplaires disponibles: {book['copies']}")
    else:
        print("Le livre retourné n'existe pas dans les enregistrements.") # Ceci est une vérification de sécurité au cas où le livre n'existerait pas dans les enregistrements des livres. On serait même tenté de proceder à un enregistrement du livre dans ce cas.

def show_borrowed_books(borrow_records, book_records, student_records):
    """
    Affiche tous les livres empruntés avec les détails de l'étudiant et les dates d'emprunt et de retour.

    :param borrow_records: Fichier qui enregistre les emprunts de livres
    :param book_records: Fichier qui enregistre les livres
    :param student_records: Fichier qui enregistre les étudiants
    """
    for record in borrow_records:
        if not record["return_back"]:  # Afficher uniquement les livres non retournés
            # Trouver les détails du livre et de l'étudiant
            book = next((b for b in book_records if b["id"] == record["book_id"]), None)
            student = next((s for s in student_records if s["id"] == record["student_id"]), None)
           
            # Afficher les informations
            if book and student:
                print(f"Livre: {book['title']} (ID: {book['id']}) - Éditeur: {book['publisher']} - Année: {book['year']}")
                print(f"Emprunté par: {student['full_name']} (Matricule: {student['id']})")
                print(f"Date d'emprunt: {record['borrow_date']}")
                print(f"Date de retour prévue: {record['return_date']}")
                print("-" * 30)
            else:
                print("Enregistrement invalide trouvé dans les emprunts.")
                print("-" * 30)

def search_borrowed_book_by_id(borrow_records, book_records, student_records, book_id):
    """
    Recherche et affiche les détails d'un livre emprunté par son ID.

    :param borrow_records: Fichier qui enregistre les emprunts de livres
    :param book_records: Fichier qui enregistre les livres
    :param student_records: Fichier qui enregistre les étudiants
    :param book_id: L'ID du livre à rechercher
    """
    found = False
    for record in borrow_records:
        if record["book_id"] == book_id and not record["return_back"]:
            book = next((b for b in book_records if b["id"] == record["book_id"]), None)
            student = next((s for s in student_records if s["id"] == record["student_id"]), None)
            if book and student:
                print(f"Livre: {book['title']} (ID: {book['id']}) - Éditeur: {book['publisher']} - Année: {book['year']}")
                print(f"Emprunté par: {student['full_name']} (Matricule: {student['id']})")
                print(f"Date d'emprunt: {record['borrow_date']}")
                print(f"Date de retour prévue: {record['return_date']}")
                print("-" * 30)
                found = True
    if not found:
        print("Aucun emprunt trouvé pour ce livre ID.")