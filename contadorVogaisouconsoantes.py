'''
    Programmer.: (C) craqu3
    Date.......: 14/02/25
    Observation: Vowel and consonant counter
'''

text = input("Enter a any text:")
list = ["a","e","i","o","u","A","E","I","O","U"]

vowel = 0
consoant = 0



for carater in text:
    if carater in list:
        vowel = vowel + 1
    elif carater == " #$%&/()}'«»@£§!-_,.~´`*^+-ºª|\\":
        pass
    else:
        consoant = consoant + 1

print(f"Consoant {consoant} | Vowel: {vowel}")