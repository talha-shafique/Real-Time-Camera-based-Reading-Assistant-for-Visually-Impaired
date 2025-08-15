import cv2
import numpy as np
from deskew import determine_skew
import math
from typing import Tuple, Union

def adjust_contrast_brightness(image, alpha=1.2, beta=0):
    return cv2.convertScaleAbs(image, alpha=alpha, beta=beta)

def denoise_image(image):
    return cv2.fastNlMeansDenoisingColored(image, None, 10, 10, 7, 15)

def binarize_image(image):
    # Convert to grayscale if it's not already
    if len(image.shape) == 3:
        image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    se = cv2.getStructuringElement(cv2.MORPH_RECT, (8, 8))
    bg = cv2.morphologyEx(image, cv2.MORPH_DILATE, se)
    out_gray = cv2.divide(image, bg, scale=255)
    _, out_binary = cv2.threshold(out_gray, 0, 255, cv2.THRESH_OTSU)
    return out_binary

def rotate(
        image: np.ndarray, angle: float, background: Union[int, Tuple[int, int, int]]
) -> np.ndarray:
    old_width, old_height = image.shape[:2]
    angle_radian = math.radians(angle)
    width = abs(np.sin(angle_radian) * old_height) + abs(np.cos(angle_radian) * old_width)
    height = abs(np.sin(angle_radian) * old_width) + abs(np.cos(angle_radian) * old_height)

    image_center = tuple(np.array(image.shape[1::-1]) / 2)
    rot_mat = cv2.getRotationMatrix2D(image_center, angle, 1.0)
    rot_mat[1, 2] += (width - old_width) / 2
    rot_mat[0, 2] += (height - old_height) / 2
    return cv2.warpAffine(image, rot_mat, (int(round(height)), int(round(width))), borderValue=background)

def deskew_image(image):
    # Convert to grayscale if it's a color image
    if len(image.shape) == 3:
        grayscale = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    else:
        grayscale = image
    angle = determine_skew(grayscale)
    return rotate(image, angle, (0, 0, 0))

def run(image):
    """Runs the complete pre-processing pipeline."""
    adjusted = adjust_contrast_brightness(image)
    denoised = denoise_image(adjusted)
    binarized = binarize_image(denoised)
    # Deskew expects a 3-channel image, so we convert the binarized image back
    binarized_3d = cv2.cvtColor(binarized, cv2.COLOR_GRAY2BGR)
    deskewed = deskew_image(binarized_3d)
    return deskewed
