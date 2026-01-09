print("UTILS FILE LOADED - CORRECT FILE")
from utilities.utils import export_data
from data import data_list

def utility_menu():
    print("\n--- Utility Menu ---")
    print("1. Search Data")
    print("2. Sort Data")
    print("3. Count Data")
    print("4. Analyze Data")
    print("5. Export Data")
    print("6. Back")

    choice = input("Choose option: ")

    if choice == "1":
        search_data()
    elif choice == "2":
        sort_data()
    elif choice == "3":
        count_data()
    elif choice == "4":
        analyze_data()
    elif choice == "5":
        export_data()
    elif choice == "6":
        return
    else:
        print("Invalid option.")

def analyze_data():
    if not data_list:
        print("No data available for analysis.")
        return
    print("Total records:", len(data_list))

from utilities.data import data_list

def export_data():
    if not data_list:
        print("No data to export.")
        return

    with open("export.txt", "w") as f:
        for item in data_list:
            f.write(str(item) + "\n")

    print("Data exported successfully")

    
