import shutil
import glob
import re
import os
from tkinter.tix import DirList
import cv2
import math
import torch
import numpy as np

# from estimate import estimate_noise
from lwa_judge import lwa_judge
from scipy import signal
from scipy import ndimage


#计算psnr
def psnr(img1, img2):
   mse = np.mean( (img1/255 - img2/255) ** 2 )
   if mse < 1.0e-10:
      return 100
   PIXEL_MAX = 1
   return 20 * math.log10(PIXEL_MAX / math.sqrt(mse))

#计算ssim
def fspecial_gauss(size, sigma):
    x, y = np.mgrid[-size//2 + 1:size//2 + 1, -size//2 + 1:size//2 + 1]
    g = np.exp(-((x**2 + y**2)/(2.0*sigma**2)))
    return g/g.sum()


def ssim(img1, img2, cs_map=False):
    img1 = img1.astype(np.float64)
    img2 = img2.astype(np.float64)
    size = 11
    sigma = 1.5
    window = fspecial_gauss(size, sigma)
    K1 = 0.01
    K2 = 0.03
    L = 255 #bitdepth of image
    C1 = (K1*L)**2
    C2 = (K2*L)**2
    mu1 = signal.fftconvolve(window, img1, mode='valid')
    mu2 = signal.fftconvolve(window, img2, mode='valid')
    mu1_sq = mu1*mu1
    mu2_sq = mu2*mu2
    mu1_mu2 = mu1*mu2
    sigma1_sq = signal.fftconvolve(window, img1*img1, mode='valid') - mu1_sq
    sigma2_sq = signal.fftconvolve(window, img2*img2, mode='valid') - mu2_sq
    sigma12 = signal.fftconvolve(window, img1*img2, mode='valid') - mu1_mu2
    if cs_map:
        return (((2*mu1_mu2 + C1)*(2*sigma12 + C2))/((mu1_sq + mu2_sq + C1)*
                    (sigma1_sq + sigma2_sq + C2)), 
                (2.0*sigma12 + C2)/(sigma1_sq + sigma2_sq + C2))
    else:
        return ((2*mu1_mu2 + C1)*(2*sigma12 + C2))/((mu1_sq + mu2_sq + C1)*
                    (sigma1_sq + sigma2_sq + C2))

def mssim(img1, img2):
    """
    refer to https://github.com/mubeta06/python/tree/master/signal_processing/sp
    """
    level = 5
    weight = np.array([0.0448, 0.2856, 0.3001, 0.2363, 0.1333])
    downsample_filter = np.ones((2, 2))/4.0
    im1 = img1.astype(np.float64)
    im2 = img2.astype(np.float64)
    mssim = np.array([])
    mcs = np.array([])
    for l in range(level):
        ssim_map, cs_map = ssim(im1, im2, cs_map=True)
        mssim = np.append(mssim, ssim_map.mean())
        mcs = np.append(mcs, cs_map.mean())
        filtered_im1 = ndimage.filters.convolve(im1, downsample_filter, 
                                                mode='reflect')
        filtered_im2 = ndimage.filters.convolve(im2, downsample_filter, 
                                                mode='reflect')
        im1 = filtered_im1[::2, ::2]
        im2 = filtered_im2[::2, ::2]
    return (np.prod(mcs[0:level-1]**weight[0:level-1])*
                    (mssim[level-1]**weight[level-1]))


if __name__ == '__main__':

    # dir = "G:/code/mylib/img/psnr/"
    # files = glob.glob('E:/Code/from robot424/result_Zero_DCE++/real2/' + '*iterations/1021_0_.png')

    # for file in files:
    #     path = dir +file.split('\\')[-2]
    #     if not os.path.exists(path):
    #         os.makedirs(path)    
    #     shutil.copy(file, path)

    # exit(0)

    list = os.listdir('img/psnr/1_iterations')

    for img_name in list:

        ori_img_path = ('img/psnr/real/' + img_name).replace('\\','/')
        other_img_dir = 'img/psnr/'.replace('\\','/')

        ori_img = cv2.imread(ori_img_path)
        print('\n{} lwa is {:.2f}'.format(img_name,lwa_judge(ori_img)))

        imgs = glob.glob(other_img_dir + '*/'+img_name)

        for img in imgs:
            other_img_color = cv2.imread(img)

            dst = cv2.medianBlur(other_img_color[:,:,::-1] , 11)
            filter_img = dst[:,:,::-1]

            psnr_val = psnr(ori_img, other_img_color)
            psnr_filter = psnr(ori_img, filter_img)

            loss = psnr_filter - psnr_val
            # mssim_val = mssim(ori_img[:,:,0], other_img_color[:,:,0])
            # mssim_val2 = mssim(ori_img[:,:,0], filter_img[:,:,0])

            # ssim_val = ssim(ori_img, other_img)
            # print(f"mssim_val: {mssim_val}, ssim_val: {ssim_val.mean()}")
            # print('psnr with {} is {:.2f},ssim is {:.2f}'.format(img.split('\\')[-2],psnr,ssim_val.mean()))
            # print('before filter psnr is {:.2f},ssim is {:.2f}\nafter filter psnr is {:.2f},ssim is {:.2f}'.format(psnr,psnr2,mssim_val,mssim_val2))
            # print('{}:before filter psnr is {:.2f},after filter psnr is {:.2f}'.format(img.split('\\')[-2],psnr_val,psnr_filter))
            
            if loss > 0:
                print('{}:psnr grow {:.2f}'.format(img.split('\\')[-2],loss))
            if loss < 0:
                print('{}:psnr down {:.2f}'.format(img.split('\\')[-2],loss))
        