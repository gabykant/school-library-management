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
    if not book or not book["available"]: # Si le livre dont l'ID est book_id n'existe pas ou existe mais n'est pas disponible (available=False), on sort de la fonction
        print("Le livre n'est pas disponible pour l'emprunt.")
        return

    # Vérifier si l'étudiant existe
    student = next((s for s in student_records if s["id"] == student_id), None)
    if not student:
        print("L'étudiant n'existe pas.")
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
    book["available"] = False
    print(f"Le livre '{book['title']}' a été emprunté par l'étudiant {student_id}.")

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
        book["available"] = True
        print(f"Le livre '{book['title']}' a été retourné par l'étudiant {student_id}.")
    else:
        print("Le livre retourné n'existe pas dans les enregistrements.") # Ceci est une vérification de sécurité au cas où le livre n'existerait pas dans les enregistrements des livres. On serait même tenté de proceder à un enregistrement du livre dans ce cas.