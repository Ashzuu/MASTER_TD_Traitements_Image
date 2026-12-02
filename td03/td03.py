import os
import cv2 as cv2
import matplotlib.pyplot as plt

PATH_TO_IMG = 'imgs/'

def exo1_1_cache(imgName: str):
    res = ""
    taille_blocs = 8
    img = cv2.imread(PATH_TO_IMG + imgName, cv2.IMREAD_GRAYSCALE)
    for x in range(img.shape[0]):
        for y in range(img.shape[1]):
            if img[x][y] % 2 == 0:
                res += '0'
            else:
                res += '1'

    converted = []
    for i in range(0, len(res), taille_blocs):
        bloc = res[i : i + taille_blocs]
        converted.append(int(bloc, 2))

    msg = ""
    for j in range(len(converted)):
        char = chr(converted[j])
        msg += char
        if msg.__contains__("Fin"):
            break

    print(msg)

def exo2_1_cache_ton_message(message:str):
    # Encodage du message (avec caractère nul '\0' pour marquer la fin)
    binaryChain: str = ""
    for letter in message + '\0':
        decimalRep = ord(letter)
        binaryChain += bin(decimalRep)[2:].zfill(8)

    # Application sur l'image
    img = cv2.imread(PATH_TO_IMG + '03_innocent_image.png', cv2.IMREAD_GRAYSCALE)
    nb_cols = img.shape[1]
    for i in range(len(binaryChain)):
        row = i // nb_cols
        col = i % nb_cols
        valueInImage = int(img[row][col])
        if binaryChain[i] == '0':
            if valueInImage % 2 == 1:
                if valueInImage != 255:
                    valueInImage += 1
                else:
                    valueInImage -= 1
        else:
            if valueInImage % 2 == 0:
                valueInImage += 1
        img[row][col] = valueInImage
    cv2.imwrite(PATH_TO_IMG + 'result/O4_encoded_message.png', img)

exo2_1_cache_ton_message("Bonjour, ceci est un message secret ! Fin")
exo1_1_cache('result/O4_encoded_message.png')