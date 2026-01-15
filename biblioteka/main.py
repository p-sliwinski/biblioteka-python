from library_manager import Library
from datetime import date


def show_menu():
    print("\n BIBLIOTEKA – MENU")
    print("1. Wyświetl książki")
    print("2. Dodaj książkę")
    print("3. Edytuj książkę")
    print("4. Usuń książkę")
    print("5. Dodaj studenta")
    print("6. Wypożycz książkę")
    print("7. Zwróć książkę")
    print("8. Raport zaległych zwrotów")
    print("0. Wyjście")


def main():
    library = Library()

    while True:
        show_menu()
        choice = input("Wybierz opcję: ")

        if choice == "1":
            for b in library.list_books():
                print(f"{b.title} | {b.author} | {b.year} | egz.: {b.copies}")

        elif choice == "2":
            library.add_book(
                input("Tytuł: "),
                input("Autor: "),
                int(input("Rok: ")),
                int(input("Strony: ")),
                int(input("Egzemplarze: "))
            )
            print("Dodano książkę")

        elif choice == "3":
            if library.edit_book(
                input("Tytuł: "),
                int(input("Nowa liczba egz.: "))
            ):
                print("Zaktualizowano")
            else:
                print("Nie znaleziono książki")

        elif choice == "4":
            library.remove_book(input("Tytuł: "))
            print("🗑 Usunięto książkę")

        elif choice == "5":
            if library.add_student(
                input("ID studenta: "),
                input("Imię i nazwisko: ")
            ):
                print("Dodano studenta")
            else:
                print("Limit studentów")

        elif choice == "6":
            if library.borrow_book(
                input("ID studenta: "),
                input("Tytuł książki: "),
                input("Data zwrotu (YYYY-MM-DD): ")
            ):
                print("Wypożyczono książkę")
            else:
                print("Nie można wypożyczyć")

        elif choice == "7":
            if library.return_book(
                input("ID studenta: "),
                input("Tytuł książki: ")
            ):
                print("Zwrócono książkę")
            else:
                print("Błąd zwrotu")

        elif choice == "8":
            today = str(date.today())
            overdue = library.overdue_loans(today)
            if not overdue:
                print("Brak zaległości")
            for l in overdue:
                print(f"{l.student_id} | {l.book_title} | {l.due_date}")

        elif choice == "0":
            print("Do widzenia!")
            break

        else:
            print("Nieprawidłowa opcja")


if __name__ == "__main__":
    main()
