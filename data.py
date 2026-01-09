data_list = []

def add_data():
    item = input("Enter data: ")
    data_list.append(item)
    print("Data added successfully!")

def view_data():
    if not data_list:
        print("No data available.")
        return
    for i, item in enumerate(data_list, start=1):
        print(f"{i}. {item}")

def update_data():
    view_data()
    index = int(input("Enter item number to update: ")) - 1
    if 0 <= index < len(data_list):
        data_list[index] = input("Enter new value: ")
        print("Data updated.")
    else:
        print("Invalid index.")

def delete_data():
    view_data()
    index = int(input("Enter item number to delete: ")) - 1
    if 0 <= index < len(data_list):
        data_list.pop(index)
        print("Data deleted.")
    else:
        print("Invalid index.")

def export_data():
    if not data_list:
        print("No data to export.")
        return

    with open("export.txt", "w") as f:
        for item in data_list:
            f.write(str(item) + "\n")

    print("Data exported successfully")

data_list = []
data_list.append("Hello Internship")
