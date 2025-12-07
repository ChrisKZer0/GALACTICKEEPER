#Form for import functions and modules

from auth import login
from utils import retry_login
import visitors
import artifacts

#Menu for visitors
def main():
    op="0"
    while op!="6":
        print("Visitors Module")
        print("1. Register Visitor")
        print("2. List Visitors")
        print("3. Search Visitor")
        print("4. Change Visitor Status")
        print("5. Delete")
        print("6. Exit")

        op=input("Select an option: ")

        if op=="1": visitors.register_visitor()
        elif op=="2": visitors.list_visitors()
        elif op=="3": visitors.search_visitor()
        elif op=="4": visitors.update_status()
        elif op=="5": visitors.delete_visitor()

#Menu for artifacts
def menu_artifacts():
    op="0"
    while op!="6":
        print("Artifacts Module")
        print("1. Register Artifact")
        print("2. List Artifacts")
        print("3. Search Artifact")
        print("4. Classify Artifacts by Rarity")
        print("5. Delete Artifact")
        print("6. Exit")

        op=input("Select an option: ")

        if op=="1": artifacts.register_artifact()
        elif op=="2": artifacts.list_artifacts()
        elif op=="3": artifacts.search_artifact()
        elif op=="4": artifacts.classify_artifacts()
        elif op=="5": artifacts.delete_artifact()

#Menu for main program
def main_menu():
    op="0"
    while op!="3":
        print("Galactic Library Keeper")
        print("1. Visitors")
        print("2. Artifacts")
        print("3. Exit")

        op=input("Select an option: ")

        if op=="1": main()
        elif op=="2": menu_artifacts()

#Part that starts the program
if __name__=="__main__":
    if retry_login(login):
        main_menu()

