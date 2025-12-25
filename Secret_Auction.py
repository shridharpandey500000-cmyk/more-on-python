from hangman_art import logo3
print("Welcome to the Blind Auction!!!!!!")
print(logo3)

def highest_bid(bid_dict):
    a=0
    for bid in bid_dict:
        bid_amount=bid_dict[bid]
        if bid_amount>a:
            a=bid_amount
    print(f"{bid} wins\nbid={a}")


game_over=False
dict={}
while game_over==False:
    player=input("What is your name?:")
    bid=int(input("What's your bid?:"))
    dict[player]=bid
    print(dict)
    ask=input("Is there anyone else?(Yes/No):")
    print("\n"*100)
    if ask=="No":
        game_over=True
        highest_bid(dict)
        
