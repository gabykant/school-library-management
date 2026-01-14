
from os import name


def isStudentExists(student_id, student_list):
    """
    Verifie si un étudiant avec le matricule (student_id) donné existe dans la liste des étudiants.

    Parameters:
    student_id (str): Le matricule de l'étudiant à vérifier.
    student_list (list): Une liste de dictionnaires d'étudiants, chacun contenant une clé 'id'.

    Returns:
    bool: True si l'étudiant existe, False sinon.
    """
    for student in student_list:
        if student.get('id') == student_id:
            return True
    return False

def register_student(student_list):
    """
    Enregistre un nouvel étudiant en demandant son matricule et son nom.

    Parameters:
    student_list (list): Une liste de dictionnaires d'étudiants où le nouvel étudiant sera ajouté.
    """
    student_id = input("Entrez le matricule de l'étudiant : ")
    if isStudentExists(student_id, student_list):
        print("Un étudiant avec ce matricule existe déjà.") # Pour éviter les doublons dans les enregistrements des étudiants.
        return

    # Récupération des autres informations de l'étudiant
    full_name = input("Entrez le nom de l'étudiant : ")
    phone_number = input("Entrez le numéro de téléphone de l'étudiant : ")
    field_study = input("Entrez la filière de l'étudiant : ")
    speciality = input("Entrez la spécialité de l'étudiant : ")
    level = input("Entrez le niveau d'étude de l'étudiant : ")
    
    student_list.append({
        "id": str.upper(student_id),
        "full_name": full_name,
        "phone_number": phone_number,
        "field_study": field_study,
        "speciality": speciality,
        "level": level
    })
    print(f"L'étudiant {full_name} avec le matricule {student_id} a été enregistré avec succès.")

def show_students(student_records):
    """
    Affiche tous les étudiants enregistrés.

    :param student_records: Fichier qui enregistre les étudiants
    """
    for student in student_records:
        print(f"Matricule: {student['id']} | Nom: {student['full_name']} | Téléphone: {student['phone_number']} | Filière: {student['field_study']} | Spécialité: {student['speciality']} | Niveau: {student['level']}")

def update_student(student_records, student_id):
    """
    Met à jour les informations d'un étudiant donné.

    :param student_records: Fichier qui enregistre les étudiants
    :param student_id: Le matricule de l'étudiant à mettre à jour
    """
    for student in student_records:
        if student["id"] == student_id:
            print("Laissez vide et appuyez sur Entrée pour conserver la valeur actuelle.")
            print("Entrez les nouvelles informations de l'étudiant :")
            new_full_name = input("Nom complet : ")
            new_phone_number = input("Numéro de téléphone : ")
            new_field_study = input("Filière : ")
            new_speciality = input("Spécialité : ")
            new_level = input("Niveau d'étude : ")

            # Si l'utilisateur laisse un champ vide, on conserve la valeur actuelle. Donc aucun changement n'est effectué pour ce champ.
            student["full_name"] = new_full_name == "" and student["full_name"] or new_full_name
            student["phone_number"] = new_phone_number == "" and student["phone_number"] or new_phone_number
            student["field_study"] = new_field_study == "" and student["field_study"] or new_field_study
            student["speciality"] = new_speciality == "" and student["speciality"] or new_speciality
            student["level"] = new_level == "" and student["level"] or new_level
            print(f"Les informations de l'étudiant {student_id} ont été mises à jour avec succès.")
            return

    print(f"Aucun étudiant trouvé avec le matricule {student_id}.")