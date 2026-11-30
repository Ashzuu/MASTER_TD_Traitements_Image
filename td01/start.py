from pathlib import Path
from matplotlib import pyplot as plt
import cv2
import numpy as np

SCRIPT_DIR = Path(__file__).resolve().parent
PATH_TO_IMAGE = str(SCRIPT_DIR / 'imgs') + '/'
PATH_TO_RESULT = SCRIPT_DIR / 'result'

def _save_result(img, exo_dir: str, func_dir: str, filename: str, is_rgb: bool = False):
    output_dir = PATH_TO_RESULT / exo_dir / func_dir
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / filename

    if is_rgb:
        to_save = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)
    else:
        to_save = img

    cv2.imwrite(str(output_path), to_save)

def memo():
    #Read image as BGR image
    img = cv2.imread(PATH_TO_IMAGE + 'circles_in_a_circle.jpg')


    #Read image as grayscale image
    #version 1
    gray = cv2.imread(PATH_TO_IMAGE +  'circles_in_a_circle.jpg',cv2.IMREAD_GRAYSCALE)
    #version 2
    gray1 = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    #Show RGB image
    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    plt.imshow(rgb)
    plt.title('my picture rgb')
    plt.show()

    #Show grayscale image
    plt.imshow(gray, cmap='gray', vmin=0, vmax=255)
    plt.title('Gray using imread function')
    plt.show()


    plt.imshow(gray1, cmap='gray', vmin=0, vmax=255)
    plt.title('Gray using cvtColor function')
    plt.show()

    #Write image in the file
    cv2.imwrite(PATH_TO_IMAGE +  'circles_in_a_circle_gray.jpg',gray)

    #image size
    print('Image height = ', img.shape[0])
    print('Image width = ', img.shape[1])

    #Get access to a pixel
    for i in range(0,3):
        for j in range(0,3):
            pixel = img[i, j]
            print('Pixel [',i,', ',j,']= ',pixel)

    #Copy image
    img_clone = img.copy()

def exo1_invert_gray():
    img = cv2.imread(PATH_TO_IMAGE + 'lena.jpg')
    imgGray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    plt.imshow(imgGray, cmap='gray', vmin=0, vmax=255)
    plt.title('Image de base')
    plt.show()

    imgGrayInvert = imgGray.copy()

    for x in range(imgGrayInvert.shape[0]):
        for y in range(imgGrayInvert.shape[1]):
            imgGrayInvert[x][y] = 255 - imgGrayInvert[x][y]
    plt.imshow(imgGrayInvert, cmap='gray', vmin=0, vmax=255)
    plt.title("Image après transformation")
    plt.show()

    _save_result(imgGrayInvert, "exo1", "exo1_invert_gray", "lena_invert_gray.jpg")

def exo2_invert_colors():
    img = cv2.imread(PATH_TO_IMAGE + 'circles_in_a_circle.jpg')
    imgColor = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    plt.imshow(imgColor)
    plt.title("Image d'origine")
    plt.show()

    imgColorInvert = imgColor.copy()

    for x in range(imgColorInvert.shape[0]):
        for y in range(imgColorInvert.shape[1]):
            imgColorInvert[x][y][0] = 255 - imgColorInvert[x][y][0]
            imgColorInvert[x][y][1] = 255 - imgColorInvert[x][y][1]
            imgColorInvert[x][y][2] = 255 - imgColorInvert[x][y][2]

    plt.imshow(imgColorInvert)
    plt.title("Image avec couleurs inversées")
    plt.show()

    _save_result(imgColorInvert, "exo2", "exo2_invert_colors", "circles_in_a_circle_invert.jpg", is_rgb=True)

def exo2_2_manipulation_colors():
    img = cv2.imread(PATH_TO_IMAGE + 'lena.jpg')
    imgColor = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    _exo2_2_only_in_one_color("red", imgColor)
    _exo2_2_only_in_one_color("green", imgColor)
    _exo2_2_only_in_one_color("blue", imgColor)

def _exo2_2_only_in_one_color(color: str, img):
    dictionaryColor = {
        "red":0,
        "green":1,
        "blue":2
    }

    chosenColor = dictionaryColor[color]
    imgOneColorOnly = img.copy()

    for x in range(imgOneColorOnly.shape[0]):
        for y in range(imgOneColorOnly.shape[1]):
            for colorValue in range(imgOneColorOnly.shape[2]):
                if colorValue != chosenColor:
                    imgOneColorOnly[x][y][colorValue] = 0

    plt.imshow(imgOneColorOnly)
    plt.show()

    _save_result(imgOneColorOnly, "exo2", "exo2_2_manipulation_colors", f"lena_only_{color}.jpg", is_rgb=True)

def exo3_binary_image(seuil:int):
    img = cv2.imread(PATH_TO_IMAGE + 'circles_in_a_circle.jpg')
    imgGray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    for x in range(imgGray.shape[0]):
        for y in range(imgGray.shape[1]):
            if imgGray[x][y] < seuil:
                imgGray[x][y] = 0
            else:
                imgGray[x][y] = 255

    plt.imshow(imgGray, cmap='gray', vmin=0, vmax=255)
    plt.show()

    _save_result(imgGray, "exo3", "exo3_binary_image", f"circles_binary_threshold_{seuil}.jpg")

def exo3_binary_image_threshold(seuil: int):
    img = cv2.imread(PATH_TO_IMAGE + 'circles_in_a_circle.jpg')
    imgGray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    ret, newImg = cv2.threshold(imgGray, seuil, 255, cv2.THRESH_BINARY)

    plt.imshow(newImg, cmap="gray", vmin=0, vmax=255)
    plt.show()

    _save_result(newImg, "exo3", "exo3_binary_image_threshold", f"circles_binary_threshold_{seuil}.jpg")

def exo4_flou1(imgName:str):
    img = cv2.imread(PATH_TO_IMAGE + imgName)
    imgColor = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    imgToCopy = imgColor.copy()

    for x in range(imgToCopy.shape[0]):
        for y in range(imgToCopy.shape[1]):
            if(x > 0 and y > 0) and (x < (imgToCopy.shape[0] - 1) and y < (imgToCopy.shape[1] - 1)):
                for px in range(imgColor.shape[2]):
                    imgToCopy[x][y][px] = (int(imgColor[x][y][px]) +
                                           int(imgColor[x - 1][y][px]) +
                                           int(imgColor[x + 1][y][px]) +
                                           int(imgColor[x][y - 1][px]) +
                                           int(imgColor[x][y + 1][px])) / 5
    plt.imshow(imgToCopy)
    plt.show()

    _save_result(imgToCopy, "exo4", "exo4_flou1", f"flou1_{imgName}", is_rgb=True)

def exo4_flou2_byName(imgName: str):
    img = cv2.imread(PATH_TO_IMAGE + imgName)
    imgColor = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    imgEdit = imgColor.copy()

    result = exo4_flou2(imgEdit)
    _save_result(result, "exo4", "exo4_flou2", f"flou2_{imgName}", is_rgb=True)
    return result

def exo4_flou2(img):
    for x in range(img.shape[0]):
        for y in range(img.shape[1]):
            for px in range(img.shape[2]):
                if (x > 0 and y > 0) and (x < (img.shape[0] - 1) and y < (img.shape[1] - 1)):
                    img[x][y][px] =     ((int)(img[x][y][px]) +
                                         (int)(img[x - 1][y - 1][px]) +
                                         (int)(img[x - 1][y][px]) +
                                         (int)(img[x - 1][y + 1][px]) +
                                         (int)(img[x][y - 1][px]) +
                                         (int)(img[x][y + 1][px]) +
                                         (int)(img[x + 1][y - 1][px]) +
                                         (int)(img[x + 1][y][px]) +
                                         (int)(img[x + 1][y + 1][px])) / 9

    plt.imshow(img)
    plt.show()

    return img

def exo4_4_blur_filtering(fileName: str):
    img = cv2.imread(PATH_TO_IMAGE + fileName)
    imgColor = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    blurImg = cv2.blur(imgColor, (10,10))

    plt.subplot(1, 2, 1)
    plt.imshow(imgColor, cmap="gray")
    plt.title("Originale")

    plt.subplot(1, 2, 2)
    plt.imshow(blurImg, cmap="gray")
    plt.title("Filtre flou")
    plt.show()

    _save_result(blurImg, "exo4", "exo4_4_blur_filtering", f"blur_{fileName}")

def exo4_5_gaussian_filter(fileName: str):
    img = cv2.imread(PATH_TO_IMAGE + fileName)
    imgColor = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    gaussianImg = cv2.GaussianBlur(imgColor, (15,15), 0)

    plt.subplot(1, 2, 1)
    plt.imshow(imgColor, cmap="gray")
    plt.title("Originale")

    plt.subplot(1, 2, 2)
    plt.imshow(gaussianImg, cmap="gray")
    plt.title("Filtre gaussian")

    plt.show()

    _save_result(gaussianImg, "exo4", "exo4_5_gaussian_filter", f"gaussian_{fileName}")

def exo4_6_median_filter(fileName: str, size: int):
    img = cv2.imread(PATH_TO_IMAGE + fileName)
    imgColor = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    medianImg = cv2.medianBlur(imgColor, size)

    plt.subplot(1, 2, 1)
    plt.imshow(imgColor, cmap='gray')
    plt.title("Originale")

    plt.subplot(1, 2, 2)
    plt.imshow(medianImg, cmap='gray')
    plt.title("Filtre médian")

    plt.show()

    _save_result(medianImg, "exo4", "exo4_6_median_filter", f"median_{size}_{fileName}")

def exo4_7_high_pass_filter(fileName: str):
    img = cv2.imread(PATH_TO_IMAGE + fileName)
    imgGray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    kernel = np.array([
        [0, -0.5, 0],
        [-0.5, 3, -0.5],
        [0, -0.5, 0]
    ], dtype=np.float32)

    sharpenedImg = cv2.filter2D(src=imgGray, ddepth=-1, kernel=kernel)

    plt.subplot(1, 2, 1)
    plt.imshow(imgGray, cmap="gray")
    plt.title("Originale")

    plt.subplot(1, 2, 2)
    plt.imshow(sharpenedImg, cmap="gray")
    plt.title("Filtre passe-haut (accentuation)")

    plt.show()

    _save_result(sharpenedImg, "exo4", "exo4_7_high_pass_filter", f"high_pass_{fileName}")

# Uncomment each exercices one by one to see results.

# --------------- EXO 1 ---------------
# exo1_invert_gray()
# --------------- EXO 2 ---------------
# exo2_invert_colors()
# exo2_2_manipulation_colors()
# --------------- EXO 3 ---------------
# exo3_binary_image(255)
# exo3_binary_image(200)
# exo3_binary_image(130)
# exo3_binary_image(100)
# exo3_binary_image(50)
# exo3_binary_image(0)
# exo3_binary_image_threshold(130)
# --------------- EXO 4 ---------------
# exo4_flou1('circles_in_a_circle.jpg')
# exo4_flou2_byName('circles_in_a_circle.jpg')
# exo4_flou2(exo4_flou2(exo4_flou2_byName('circles_in_a_circle.jpg')))

# exo4_4_blur_filtering('lena_gauss1.jpg')
# exo4_4_blur_filtering('lena_gauss2.jpg')
# exo4_4_blur_filtering('lena_sp1.png')
# exo4_4_blur_filtering('lena_sp2.png')

# exo4_5_gaussian_filter('lena_gauss1.jpg')
# exo4_5_gaussian_filter('lena_gauss2.jpg')
# exo4_5_gaussian_filter('lena_sp1.png')
# exo4_5_gaussian_filter('lena_sp2.png')

# exo4_6_median_filter('lena_gauss1.jpg', 7)
# exo4_6_median_filter('lena_gauss2.jpg', 7)
# exo4_6_median_filter('lena_sp1.png', 7)
# exo4_6_median_filter('lena_sp2.png', 7)

# exo4_7_high_pass_filter('lena.jpg')