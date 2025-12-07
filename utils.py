#Function for retrying login
def retry_login(func, attempts=3):
    if attempts <= 0:
        print("\nMaximum login attempts exceeded. Access denied.\n")
        return False
    
    if func():
        return True
    else:
        print(f"You have {attempts - 1} attempts remaining.\n")
        return retry_login(func, attempts - 1)

#Function for use *args to print tables
def print_table(*rows):
    for row in rows:
        print(" | ".join(row))

#Function for filtering **kwargs artifacts
def filter_by_kwargs(data, **filters):
    resul=[]
    for item in data:
        if all(item[key]==value for key, value in filters.items()):
            resul.append(item)
    return resul

