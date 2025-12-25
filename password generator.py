import random
print("Welcome to the password generator!!!!!!\n")
alphabets=["A","a","B","b","C","c","D","d","E","e","F","f","G","g","H","h","I","i","J","j","K","k","L","l","M","m","N","n","O","o","P","p","Q","q","R","S","s","T","t","U","u","V","v","W","w","X","x","Y","y","Z","z"]
number=["0","1","2","3","4","5","6","7","8","9"]
symbols=["!","@","#","$","%","^","&","*","+"]

a= alphabets+number+symbols
b= random.choice(a)

c=int(input("How many alphabets would you like?:"))
d=int(input("How many symbols would you like?:"))
e=int(input("How many numbers would you like?:"))

password= []

for char in range(1, c+1, 1):
    password += random.choice(alphabets)# password.append(random.choice(alphabets))

for char in range(1, e+1, 1):
    password += random.choice(number)   # password.append(random.choice(number))

for char in range(1, d+1, 1):
    password += random.choice(symbols)  # password.append(random.choice(symbols))

new=""                                  # random.shuffle(password)
for char in range(1,c+d+e+1,1):         # new=""
    new += random.choice(password)      # for pass in password:
print(f"password={new}")                              #   new += password
                                        # print(password)