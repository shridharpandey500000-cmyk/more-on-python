print("Welcome to rollarcoaster ride!!!")
height= int(input("what is your height?:"))

if height>120:
    age= int(input("what is your age?:"))
    if age<8:
        print("Sorry you cannot ride the rollarcoaster.")
    elif age<12:
        Bill= 5
        photo=input("Do you want a photograph?(yes/no):")
        if photo=="yes":
            print(f"Your total bill is {Bill}+5= ${Bill+5} ")
        else:
            print(f"You have to pay ${Bill}.")
    elif age<18:
        Bill= 7
        photo=input("Do you want a photograph?(yes/no):")
        if photo=="yes":
            print(f"Your total bill is {Bill}+5= ${Bill+5} ")
        else:
            print(f"You have to pay ${Bill}.")
    elif age>=45 and age<=55:
        print("Everything is ok, you can go on for free!!.")
    else:
        Bill= 12
        photo=input("Do you want a photograph?(yes/no):")
        if photo=="yes":
            print(f"Your total bill is {Bill}+5= ${Bill+5} ")
        else:
            print(f"You have to pay ${Bill}.")
else:
    print("Sorry you cannot ride the rollarcoaster.")