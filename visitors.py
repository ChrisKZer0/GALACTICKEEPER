
#Import necessary functions from storage
from storage import read_csv, write_csv, append_csv

#Variables for visitor file and its fields
VISITOR_FILE="visitors.csv"
FIELDS=["id, name, species, status"]

#Function to generate unique IDs
def generate_unique_id():
    data=read_csv(VISITOR_FILE)
    return {v["id"] for v in data}

#Function to register
def register_visitor():
    ids=generate_unique_id()

    vid=input("Unique ID: ")
    while vid in ids:
        print("ID already exists. Please enter a different one.")
        vid=input("Unique ID: ")

    name=input("Name: ")
    species=input("Species: ")
    status="active"

    new_visitor={
        "id":vid,
        "name":name,
        "species":species,
        "status":status
    }

    append_csv(VISITOR_FILE, new_visitor, FIELDS)
    print("\n\033[32mVisitor registered successfully.\033[0m\n")

#Function to list visitors
def list_visitors():
    data=read_csv(VISITOR_FILE)
    print("\nList of Visitors:")
    for v in data:
        print(tuple(v.values()))
    print()

#Function to search for a visitor by ID
def search_visitor():
    vid=input("Search by ID: ")
    data=read_csv(VISITOR_FILE)
    for v in data:
        if v["id"]==vid:
            print("\nVisitor found:", tuple(v.values()))
            return
    print("\n\033[31mVisitor not found.\033[0m\n")

#Function to update visitor status
def update_status():
    vid=input("Visitor ID to update status: ")
    data=read_csv(VISITOR_FILE)
    found=False

    for v in data:
        if v["id"]==vid:
            found=True
            v["status"]="inactive" if v["status"]=="active" else "active"

        if not found:
            print("\n\033[31mVisitor not found.\033[0m\n")
            return

        write_csv(VISITOR_FILE, data, FIELDS)
        print("\n\033[32mVisitor status updated successfully.\033[0m\n")

#Function to delete a visitor
def delete_visitor():
    vid=input("Visitor ID to delete: ")
    data=read_csv(VISITOR_FILE)

    update=[v for v in data if v["id"]!=vid]

    write_csv(VISITOR_FILE, update, FIELDS)
    print("\n\033[32mVisitor deleted successfully.\033[0m\n")

#Function to get visitor status
def visitor_status():
    data=read_csv(VISITOR_FILE)
    total=len(data)
    active=sum(1 for v in data if v["status"]=="active")
    inactive=total-active

    species={}
    for v in data:
        species [v["specie"]]==species.get(v["specie"],0)+1

        print("\nStatistics:")
        print(f"Total Visitors: {total}")
        print(f"Active Visitors: {active}")
        print(f"Inactive Visitors: {inactive}")
        print("Visitors by Species:")
        print()