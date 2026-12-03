import cv2 as cv2
import matplotlib.pyplot as plt
import numpy as np

PATH_TO_IMG = 'imgs/'

def exo1():
    backgroundColor = cv2.cvtColor(cv2.imread(PATH_TO_IMG + '01_background.jpg'), cv2.COLOR_BGR2RGB)
    imgColor = cv2.cvtColor(cv2.imread(PATH_TO_IMG + '01_object.jpg'), cv2.COLOR_BGR2RGB)

    img_modified = exo1_substraction(imgColor, backgroundColor)
    plt.imshow(img_modified)
    plt.show()


def exo1_substraction(img, background):
    backSub = cv2.createBackgroundSubtractorMOG2()
    _ = backSub.apply(background)
    mask = backSub.apply(img)

    return cv2.bitwise_and(img, img, None, mask)

def exo2():
    background = cv2.cvtColor(cv2.imread(PATH_TO_IMG + '02_background.JPG'), cv2.COLOR_BGR2RGB)
    personnage = cv2.cvtColor(cv2.imread(PATH_TO_IMG + '02_personage.png'), cv2.COLOR_BGR2RGB)
    personnage_alpha = cv2.cvtColor(cv2.imread(PATH_TO_IMG + '02_personage_alpha.png'), cv2.COLOR_BGR2RGB)

    image_incrusted = exo2_incrustation(background, personnage, personnage_alpha)
    plt.imshow(image_incrusted)
    plt.show()

def exo2_incrustation(background, personnage, alpha_perso):
    background = background.astype(np.float32)
    personnage = personnage.astype(np.float32)
    alpha_perso = alpha_perso.astype(np.float32)

    alpha = alpha_perso / 255.0

    finalImg = background.copy()

    height_bg, width_bg, _ = background.shape
    height_perso, width_perso, _ = personnage.shape
    y0, x0 = height_bg - height_perso, width_bg - width_perso
    roi_bg = finalImg[y0:height_bg, x0:width_bg]

    foreground = alpha * personnage
    masked_bg = (1.0 - alpha) * roi_bg
    finalImg[y0:height_bg, x0:width_bg] = foreground + masked_bg

    return np.clip(finalImg, 0, 255).astype(np.uint8)


# exo1()
exo2()
