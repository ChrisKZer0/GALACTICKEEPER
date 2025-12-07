
from storage import read_csv

#This function handles administrator login by verifying credentials in the data.

def login():
    username=input("Administrator ID: ")
    password=input("Password: ")

    admins=read_csv("admin_access.csv")

    #Part for verifying admin credentials
    for admin in admins:
        if admin["username"]==username and admin["password"]==password:
            print("\n\033[32mAccess granted. Welcome, commander.\033[0m\n")
            return True
        
    print("\n\033[31mIncorrect credentials.\033[0m\n")
    return False
