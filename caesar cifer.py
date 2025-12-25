
# alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

# a=input("what is the word:")
# b=int(input("Shift:"))

# def decript(word2,shift2):
#     coded2=""
#     for char in word2:
#         shifted_letter = alphabet.index(char) - shift2
#         shifted_letter= shifted_letter % len(alphabet)
#         coded2+=alphabet[shifted_letter]

#     print(coded2)

# def encript(word,shift):
#     coded=""
#     for char in word:
#         shifted_letter = alphabet.index(char) + shift
#         shifted_letter= shifted_letter % len(alphabet)
#         coded+=alphabet[shifted_letter]

#     print(coded)
#     d=input("do you want to decript the code?(Yes/No)")
#     if d=="Yes":
#         decript(word2=coded,shift2=b)
# encript(word=a,shift=b)
from hangman_art import logo2
print(logo2)
alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']



def caesar(original_text, shift_amount, encode_or_decode):
    output_text = ""
    if encode_or_decode == "decode":
       shift_amount *= -1
    for letter in original_text:
        if letter not in alphabet:
            output_text += letter
        else:
            shifted_position = alphabet.index(letter) + shift_amount
            shifted_position %= len(alphabet)
            output_text += alphabet[shifted_position]
    print(f"Here is the {encode_or_decode}d result: {output_text}")


should_continue=True

while should_continue==True:
    
    direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
    text = input("Type your message:\n").lower()
    shift = int(input("Type the shift number:\n"))

    caesar(original_text=text, shift_amount=shift, encode_or_decode=direction)
    f=input("would you like to continue?(Yes/No):\n")
    if f=="Yes":
        should_continue=True
    elif f=="No":
        print("Good Bye")
        should_continue=False



