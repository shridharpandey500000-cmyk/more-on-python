print("\n\nWelcome to our pizza shop!!!")
print('''
 ____                   
/    \			
  u  u|      _______    
    \ |  .-''#%&#&%#``-.   
   = /  ((%&#&#&%&VK&%&))  
    |    `-._#%&##&%_.-'   
 /\/\`--.   `-."".-'
 |  |    \   /`./          
 |\/|  \  `-'  /
 || |   \     /            VK


''')
Q=input("What size pizza do you want(Mini, Medium or Large):")
P=input("Do you want to add pepperoni?(Yes/No):")
R=input("Do yo want extra cheese?(Yes/No):")

# Selection of size of pizza
if Q=="Mini":
    Bill=15
elif Q=="Medium":
    Bill=20
else:
    Bill=25

# Add of pepperoni
if P=="Yes":
    if Q=="Mini":
        Bill+=2
    else:
        Bill+=3

# Add cheese
if R=="Yes":
    Bill+=1

print(f"Your total bill is: ${Bill}")
