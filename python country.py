def display_menu():
    print("The Country List Program")
    print()
    print("COMMAND MENU")
    print("view - View a country")
    print("add - Add a country")
    print("del - Delete a country") 
    print("exit - Exit program")
    print() 
countries = {
    "Canada": "Ottawa",
    "Mexico": "Mexico City",
    "United States": "Washington D.C." } 
def view():
    for country, capital in countries.items():
        print(f"{country} - {capital}")
def add():
    country = input("Enter country:")
    if country in countries:
        print("Country already exists.")  
    else:
        capital = input("Enter capital:")
        countries[country] = capital
        print(f"{country} was added.")
def delete():
    country = input("Enter country to delete: ") 
    if country in countries:
        del countries[country] 
        print(f"{country} was deleted.")
    else:
        print("Country not found.") 
def main():
    display_menu()
    while True:
        command = input("Command:")
        if command == "view":
            view()
        elif command == "add":
            add()
        elif command == "del":
            delete()
        elif command == "exit":
            print("Bye!")
            break
    else:
        print("Invalid command. Please try again.")  
main() 

              


