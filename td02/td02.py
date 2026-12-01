import cv2 as cv2
import matplotlib.pyplot as plt
import numpy as np

PATH_TO_IMG = 'imgs/'


def _get_voisins(x, y, img):
    voisins = []
    if 0 < x < img.shape[0] - 1 and 0 < y < img.shape[1] - 1:
        voisins.append(img[x - 1][y - 1])
        voisins.append(img[x - 1][y])
        voisins.append(img[x - 1][y + 1])
        voisins.append(img[x][y - 1])
        voisins.append(img[x][y + 1])
        voisins.append(img[x + 1][y - 1])
        voisins.append(img[x + 1][y])
        voisins.append(img[x + 1][y + 1])
    return voisins


def exo1_1(imageName: str, seuil: int):
    img = cv2.imread(PATH_TO_IMG + imageName, cv2.COLOR_BGR2GRAY)
    newImg = exo1_1_seuil(img, seuil)
    plt.imshow(newImg, cmap='gray')
    plt.show()

    return newImg


def exo1_1_seuil(img, seuil: int):
    for x in range(img.shape[0]):
        for y in range(img.shape[1]):
            if img[x][y] > seuil:
                img[x][y] = 0
            else:
                img[x][y] = 255

    return img


def exo1_2_erosion(img):
    newImg = img.copy()
    for x in range(newImg.shape[0]):
        for y in range(newImg.shape[1]):
            voisins = _get_voisins(x, y, img)
            areAllFull = True
            for voisin in voisins:
                if voisin == 0:
                    areAllFull = False
                    break
            if areAllFull:
                newImg[x][y] = 255
            else:
                newImg[x][y] = 0

    plt.imshow(newImg, cmap="gray")
    plt.show()

    return newImg


def exo1_3_dilate(img):
    newImg = img.copy()
    for x in range(newImg.shape[0]):
        for y in range(newImg.shape[1]):
            voisins = _get_voisins(x, y, img)
            hasAnyFull = False
            for voisin in voisins:
                if voisin == 255:
                    hasAnyFull = True
                    break
            if hasAnyFull:
                newImg[x][y] = 255
            else:
                newImg[x][y] = 0

    plt.imshow(newImg, cmap="gray")
    plt.show()

    return newImg

def exo1_4_banana(imgName: str):
    _, axarr = plt.subplots(1, 5, figsize=(16, 4))

    img = cv2.imread(PATH_TO_IMG + imgName, cv2.IMREAD_GRAYSCALE)
    _, img_bin = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)
    axarr[0].imshow(img_bin, cmap='gray')
    axarr[0].set_title('Binarisée')
    kernel_close = np.ones((25, 25), np.uint8)
    img_clean = cv2.morphologyEx(img_bin, cv2.MORPH_CLOSE, kernel_close)
    axarr[1].imshow(img_clean, cmap='gray')
    axarr[1].set_title('Nettoyée (fermeture)')

    kernel_contour = np.ones((3, 3), np.uint8)
    img_dilated = cv2.dilate(img_clean, kernel_contour)
    img_eroded = cv2.erode(img_clean, kernel_contour)
    axarr[2].imshow(img_dilated, cmap='gray')
    axarr[2].set_title('Dilatée')
    axarr[3].imshow(img_eroded, cmap='gray')
    axarr[3].set_title('Érodée')
    img_contour = np.where((img_dilated == 255) & (img_eroded == 0), 0, 255).astype(np.uint8)
    axarr[4].imshow(img_contour, cmap='gray')
    axarr[4].set_title('Contour')

    plt.tight_layout()
    plt.show()

def exo2_1_charly(source_name: str = 'source.jpg', template_name: str = 'template.jpg'):
    img = cv2.imread(PATH_TO_IMG + source_name)
    template = cv2.imread(PATH_TO_IMG + template_name)

    h, w = template.shape[:2]

    res = cv2.matchTemplate(img, template, cv2.TM_CCORR_NORMED)
    _, max_val, _, max_loc = cv2.minMaxLoc(res)
    top_left = max_loc
    bottom_right = (top_left[0] + w, top_left[1] + h)

    cv2.rectangle(img, top_left, bottom_right, (0, 0, 255), 8)

    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    plt.figure(figsize=(16, 5))
    plt.subplot(121)
    plt.imshow(res, cmap='gray')
    plt.plot(max_loc[0], max_loc[1], 'ro', markersize=14, fillstyle='none', markeredgewidth=2)
    plt.title('Matching Result'), plt.xticks([]), plt.yticks([])

    plt.subplot(122)
    plt.imshow(img_rgb)
    plt.title(f'Detected Point {top_left}'), plt.xticks([]), plt.yticks([])

    plt.tight_layout()
    plt.show()

def exo3_sobel(img_name: str = "lena.jpg"):
    img = cv2.imread(PATH_TO_IMG + img_name, cv2.IMREAD_GRAYSCALE)

    sobelx = cv2.Sobel(img, cv2.CV_64F, 1, 0, ksize=3)
    sobely = cv2.Sobel(img, cv2.CV_64F, 0, 1, ksize=3)

    sobel_contours = cv2.magnitude(sobelx, sobely)

    plt.figure(figsize=(15, 5))
    plt.subplot(131)
    plt.imshow(sobelx, cmap='gray')
    plt.title('Gradient X (Sobel X)'), plt.xticks([]), plt.yticks([])

    plt.subplot(132)
    plt.imshow(sobely, cmap='gray')
    plt.title('Gradient Y (Sobel Y)'), plt.xticks([]), plt.yticks([])

    plt.subplot(133)
    plt.imshow(sobel_contours, cmap='gray')
    plt.title('Contours (norme du gradient)'), plt.xticks([]), plt.yticks([])

    plt.tight_layout()
    plt.show()

def exo4_coins(img_name: str = 'chessboard.png', thresh: int = 75):
    img = cv2.imread(PATH_TO_IMG + img_name)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    dst = cv2.cornerHarris(np.float32(gray), 2, 3, 0.04)
    dst_norm = cv2.normalize(dst, None, 0, 255, cv2.NORM_MINMAX, cv2.CV_32FC1)
    corners_mask = cv2.dilate((dst_norm > thresh).astype(np.uint8), None)
    img[corners_mask == 1] = [0, 0, 255]

    plt.figure(figsize=(8, 8))
    plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    plt.title(f'Coins Harris (thresh = {thresh})')
    plt.xticks([]), plt.yticks([])
    plt.show()

def photomaton(img):
    h, w = img.shape[:2]
    if h % 2 != 0 or w % 2 != 0:
        raise ValueError(f"Les dimensions de l'image doivent être paires, reçu {h}x{w}.")

    new_img = np.empty_like(img)
    new_img[:h // 2, :w // 2] = img[0::2, 0::2]
    new_img[:h // 2, w // 2:] = img[0::2, 1::2]
    new_img[h // 2:, :w // 2] = img[1::2, 0::2]
    new_img[h // 2:, w // 2:] = img[1::2, 1::2]
    return new_img


def exo5_photomaton(img_name: str = 'lena_256.jpg', iterations: int = 1):
    img = cv2.imread(PATH_TO_IMG + img_name)
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    res = img_rgb.copy()
    for _ in range(iterations):
        res = photomaton(res)

    plt.figure(figsize=(10, 5))
    plt.subplot(121)
    plt.imshow(img_rgb)

    plt.subplot(122)
    plt.imshow(res)

    plt.tight_layout()
    plt.show()

# exo1_1('morph_1.pgm', 50)
# exo1_1('morph_1.pgm', 100)
# exo1_1('morph_1.pgm', 150)
# exo1_2_erosion(exo1_2_erosion(exo1_3_dilate(exo1_1('morph_1.pgm', 200))))
# exo1_1('morph_2.pgm', 160)
# exo1_1('morph_3.pgm', 150)

# exo1_4_banana('banane.jpg')
# exo2_1_charly(source_name='source.jpg', template_name='template.jpg')
# exo3_sobel()
# exo4_coins()
exo5_photomaton()
