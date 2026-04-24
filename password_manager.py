import csv
import sys
import re
import random
from tabulate import tabulate
import string

class PasswordManager:
    def __init__(self):
        self.data = self.load()
        
    # getter and self setter
    def load(self):
        data = []
        try:
            with open("passwords.csv",'r') as file:   
                reader = csv.DictReader(file)       
                for row in reader:
                    data.append({"service" : row['service'], "username": row['username'] , "password":row['password']})
                return sorted(data, key=lambda d: d["service"])
        except FileNotFoundError:
            self.save(exists=False) 
            self.load()   
            
        



    def save(self , exists=True):
        with open("passwords.csv" , "w") as file:
            writer = csv.DictWriter(file , fieldnames=["service" , "username", "password"])
            writer.writeheader()
            if exists:
                for s in self.data:
                    writer.writerow(s)
    
    def suggest(self):
        suggestions = []
        for i in range(3):
            temp = []
            temp.append(f"[{i+1}]")
            temp.append(generate_password())
            suggestions.append(temp)
        suggestions.append(["[4]", "Create your own"])

        print(suggestions[0][1])
        print(tabulate(suggestions, tablefmt="rounded_grid", headers= ["Select" ,"Suggestions"]))
        choice = input("")
        match choice:
            case "1":
                password = suggestions[0][1]
            case "2":
                password = suggestions[1][1]
            case "3":
                password = suggestions[2][1]
            case "4":
                password = input("Password: ")
        return password

    # done    
    def add(self):
        service = input("Service: ").title()
        username = input("Username: ")
        password = self.suggest()
        if validate_password(password, comments=True):
            self.data.append({"service" : service, "username": username , "password":password})
            self.save()
    # done
    def get(self):
        userinput = input("Which service?\n")
        target = []
        for row in self.data:
            if row['service'].lower() == userinput.lower():
                target.append(row)
        if len(target) > 0:
            print(tabulate(target, headers="keys" , tablefmt="rounded_grid"))
    # done
    def delete(self):
        userinput = input("Which service do you want to delete?\n")
        temp1 = []
        temp2 = []
        for row in self.data:
            if row['service'].lower() == userinput.lower():
                temp1.append(row)
            else:
                temp2.append(row)
        
        print(tabulate(temp1, headers="keys" , tablefmt="rounded_grid"))
        userinput = input("Are you sure?\n[1] Yes.   [2] No.\n")
        if userinput == "1":
            print("done")
            self.data = temp2
            self.save()
        elif userinput == "2":
            return 
        
        ...
    # done
    def list_all(self):


        print(tabulate(self.data, headers="keys" , tablefmt="rounded_grid"))
    

    

def main():
    pm = PasswordManager()
    while True:
        userchoice = get_input(pm)
    
    
    

def get_input(pm):
    inp = [
["[1] |    Add password"],
["[2] |    Get password"],
["[3] |    Delete password"],
["[4] |    List all services"],
["[5] |    Quit"]
]
    print(tabulate(inp, tablefmt="rounded_grid"))
    choice = input()
    match choice:
        case "1":
            return pm.add()
        case "2":
            return pm.get()
        case "3":
            return pm.delete()
        case "4":
            return pm.list_all()
        case "5":
            sys.exit()

def validate_password(word, comments=False):
    COMMON_PASSWORDS = [
    "123456",
    "password",
    "123456789",
    "12345",
    "12345678",
    "qwerty",
    "1234567",
    "111111",
    "123123",
    "abc123",
    "password1",
    "1234",
    "iloveyou",
    "admin",
    "welcome",
    "monkey",
    "login",
    "princess",
    "dragon",
    "qwerty123",
    "sunshine",
    "football",
    "baseball",
    "letmein",
    "shadow",
    "master",
    "superman",
    "harley",
    "password123",
    "welcome123",
    "admin123",
    "qazwsx",
    "trustno1",
    "hello",
    "freedom",
    "whatever",
    "qwertyuiop",
    "starwars",
    "passw0rd",
    "654321",
    "7777777",
    "1q2w3e4r",
    "zaq12wsx",
    "q1w2e3r4",
    "000000",
    "123qwe",
    "killer",
    "hottie",
    "loveme",
    "cheese",
    "batman",
    "pokemon",
    "secret",
    "ginger",
    "summer",
    "winter",
    "autumn",
    "spring",
    "test",
    "guest"
]
    if not len(word) > 8:
        if comments:
            print("Password must be 8 or more characters.")
        return False
    if not re.search(r"[a-z]", word):
        if comments:
            print("Missing lowercase.")
        return False
    if not re.search(r"[0-9]", word):
        if comments:
            print("Missing digit.")
        return False
    if word in COMMON_PASSWORDS:
        if comments:
            print("Password must be 8 or more characters.")
        return False
    
    return True
        


        
        
    



def generate_password():
    characters = string.ascii_letters + string.digits + string.punctuation

    length = random.randint(8, 15)
    while True:
        gen_pass = ""
        for i in range(length):
            gen_pass += random.choice(characters)
        if validate_password(gen_pass):
            break

    return gen_pass




    

    
if __name__ == "__main__":
    main()