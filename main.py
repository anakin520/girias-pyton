import random
meme_dict = {
            "CRINGE": "Algo vergonhoso ou constrangedor",
            "STALKEAR": "Investigar a vida de alguém online",
            'AURA': 'uma pessoa que faz o certo',
            "EGO": "uma pessoa que confia muito nela mesma",
            "HATER": " uma pessoa que se acha superior as outras",
            
            }



word = input("Digite uma palavra moderna que você não entende (escreva todo a palavra em letras maiúsculas): ")



if word in meme_dict.keys():
    print(meme_dict[word])
    # O que devemos fazer se a palavra for encontrada?
else:
    print("palavra nao encontrada")
    # O que devemos fazer se a palavra não for encontrada?
