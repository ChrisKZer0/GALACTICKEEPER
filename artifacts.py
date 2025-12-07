
#Actions for calling artifact reading and writing functions
from storage import read_csv, write_csv, append_csv
from utils import filter_by_kwargs

#Constants
ART_FILE="artifacts.csv"
FIELDS=["code, description, rarity, status"]

#Functions to register, list, search, classify, and delete artifacts
def register_artifact():
    code=input("unique code: ")
    description=input("Description: ")
    rarity=input("Rarity (common, rare, epic, legendary): ")
    status="available"

    row={
        "code":code,
        "description":description,
        "rarity":rarity,
        "status":status
        }
    
    append_csv(ART_FILE, row, FIELDS)
    print("\n\033[32mArtifact registered successfully.\033[0m\n")

def list_artifacts():
    data=read_csv(ART_FILE)
    for a in data:
        print(tuple(a.values()))
    print()

def search_artifact():
    cod=input("Code: ")
    data=read_csv(ART_FILE)

    for a in data:
        if a["code"]==cod:
            print(tuple(a.values()))
            return
    print("\n\033[31mArtifact not found.\033[0m\n")

def classify_artifacts():
    rarity=input("Rarity to filter by (common, rare, epic, legendary): ")
    data=read_csv(ART_FILE)
    result=filter_by_kwargs(data, rarity=rarity)

    print(f"\nArtifacts with rarity\n")
    for r in result:
        print(tuple(r.values()))
    print()

def delete_artifact():
    cod=input("Code: ")
    data=read_csv(ART_FILE)
    new_data=[a for a in data if a["code"]!=cod]
    write_csv(ART_FILE, new_data, FIELDS)
    print("\n\033[32mArtifact deleted successfully.\033[0m\n")


