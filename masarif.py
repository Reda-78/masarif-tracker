import json
from unicodedata import category
def hfed():
    with open("masarif.json", "w") as f:
        json.dump(masarif, f)

def hmel():
    try:
        with open("masarif.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

masarif = hmel()

def zid_masrouf():
    smiya = input("Chno chrit? ")
    try:
        tman = float(input("B ch7al? "))
    except ValueError:
        print("Khass ykoun ra9m")
        return
    category = input("Category (makla, transport, kra2...)? ")
    masarif.append({"smiya": smiya, "tman": tman, "category": category})
    print("Tzad!")
    hfed()

def chouf_kolchi():
    for m in masarif:
        print(m["smiya"], ":", m["tman"], "DH")

def par_category():
    totaux = {}
    for m in masarif:
        c = m["category"]
        totaux[c] = totaux.get(c, 0) + m["tman"]
    for c, t in totaux.items():
        print(c, ":", t, "DH")

def majmou3():
    total = 0
    for m in masarif:
        total = total + m["tman"]
    print("L'majmou3:", total, "DH")

def mse7():
    for i, m in enumerate(masarif, 1):
        print(i, "-", m["smiya"], ":", m["tman"], "DH")
    try:
        ra9m = int(input("Ina ra9m bghiti tms7? "))
        masarif.pop(ra9m - 1)
        hfed()
        print("Tmse7!")
    except (ValueError, IndexError):
        print("Ra9m ghalat")    

while True:
    print("\n1 = Zid masrouf")
    print("2 = Chouf kolchi")
    print("3 = L'majmou3")
    print("4 = Khrouj")
    print("5 = Par Category")
    print("6 = Mse7")
    khtiar = input("Khtar: ")

    if khtiar == "1":
        zid_masrouf()
    elif khtiar == "2":
        chouf_kolchi()
    elif khtiar == "3":
        majmou3()
    elif khtiar == "4":
        break
    elif khtiar == "5":
        par_category()
    elif khtiar == "6":
        mse7()
    else:
        print("Khtiar ghalat")
    
    input("\nDghat Enter bach trje3 l menu...")    