import numpy as np
import math
import cv2
import glob

from matplotlib import pyplot as plt

from lwa_judge import lwa_judge
from psnr_ssim import psnr
from scipy.signal import convolve2d

import cv2
from skimage.restoration import estimate_sigma

def estimate_noise(img):

    return estimate_sigma(img, multichannel=True, average_sigmas=True)


def estimate_noise2(I):

    H, W = I.shape

    M = [[1, -2, 1],
    [-2, 4, -2],
    [1, -2, 1]]

    sigma = np.sum(np.sum(np.absolute(convolve2d(I, M))))
    sigma = sigma * math.sqrt(0.5 * math.pi) / (6 * (W-2) * (H-2))

    return sigma

ori_img = cv2.imread('img/psnr/real/101_0_.png')
print(estimate_noise(ori_img))
files = glob.glob('img/psnr/' + '*_iterations/101_0_.png')



for img_path in files:

    img_color = cv2.imread(img_path)

    
    sigma = estimate_noise(img_color)
    dst = cv2.GaussianBlur(img_color ,(9,9),sigmaX=sigma, sigmaY=sigma)
    dst = cv2.medianBlur(dst , 3)
    
    img_gray = cv2.imread(img_path, 0)

    psnr1 = psnr(img_color, ori_img)
    psnr2 = psnr(dst, ori_img)

    print('lwa: {:.2f}  noise:{:.2f},{:.2f}   psnr:{:.2f},{:.2f}'.format(lwa_judge(img_color), estimate_noise(img_color), estimate_noise(dst),psnr1,psnr2))

    test = dst - img_color
    plt.subplot(131), plt.imshow(img_color)
    plt.subplot(132), plt.imshow(dst)
    plt.subplot(133), plt.imshow(test)
    # plt.show()



    

