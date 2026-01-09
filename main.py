import os
from menu import show_menu
from storage.connect import data_loader, data_record
from src.book import add_book, show_books
from src.borrow import borrow_book, return_book

APP_DIR = os.path.dirname(os.path.abspath(__file__))
STORAGE_DIR = os.path.join(APP_DIR, "storage")

BOOKSHOP = os.path.join(STORAGE_DIR, "book_record.json")
STUDENT = os.path.join(STORAGE_DIR, "student_record.json")
BORROW = os.path.join(STORAGE_DIR, "borrow_record.json")

def main():

    bookshop = data_loader(BOOKSHOP)
    borrow = data_loader(BORROW)
    students = data_loader(STUDENT)

    while True:
        show_menu()
        selected = input("Quelle opération souhaitez-vous ?")

        if selected == "1":
            add_book(bookshop)
            data_record(BOOKSHOP, bookshop)

        elif selected == "2":
            show_books(bookshop)

        elif selected == "3":
            book_id = int(input("Entrez l'ID du livre à emprunter : "))
            student_id = input("Entrez le matricule de l'étudiant : ")
            borrow_book(borrow, bookshop, students, book_id, str.upper(student_id))
            data_record(BORROW, borrow)
            data_record(BOOKSHOP, bookshop)

        elif selected == "4":
            book_id = int(input("Entrez l'ID du livre à retourner : "))
            student_id = input("Entrez le matricule de l'étudiant : ")
            return_book(borrow, bookshop, book_id, str.upper(student_id))
            data_record(BORROW, borrow)
            data_record(BOOKSHOP, bookshop)

        elif selected == "5":
            from src.student import register_student
            register_student(students)
            data_record(STUDENT, students)

        elif selected == "6":
            print("Fonctionnalité en cours d'implementation")

        elif selected == "7":
            print("Fonctionnalité en cours d'implementation")

        elif selected == "8":
            print("Fonctionnalité en cours d'implementation")

        elif selected == "0":
            print("Au revoir !")
            break
        
        else:
            print("Choix non défini")

main()