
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
        "id": str.capitalize(student_id),
        "full_name": full_name,
        "phone_number": phone_number,
        "field_study": field_study,
        "speciality": speciality,
        "level": level
    })
    print(f"L'étudiant {full_name} avec le matricule {student_id} a été enregistré avec succès.")