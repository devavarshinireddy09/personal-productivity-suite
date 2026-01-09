def main_menu():
    while True:
        print("\n===== PERSONAL PRODUCTIVITY SUITE =====")
        print("1. Calculator")
        print("2. Notes Manager")
        print("3. Timer")
        print("4. File Organizer")
        print("5. Exit")

        try:
            choice = input("Enter your choice: ")

            if choice == "1":
                from calculator import Calculator
                Calculator().run()

            elif choice == "2":
                from notes.notes_manager import NotesManager
                NotesManager().run()

            elif choice == "3":
                from timer.timer import Timer
                Timer().run()

            elif choice == "4":
                from file_organizer.organizer import FileOrganizer
                FileOrganizer().run()

            elif choice == "5":
                print("Exiting... Goodbye 👋")
                break

            else:
                print("❌ Invalid choice. Enter 1–5 only.")

        except Exception as e:
            print("⚠️ Error occurred:", e)


if __name__ == "__main__":
    main_menu()
