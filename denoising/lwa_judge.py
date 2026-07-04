import cv2
import numpy as np
import glob

def get_illuminance(image):
    Ir, Ig, Ib =  image[:,:,2],image[:,:,1],image[:,:,0]
    Lw = 0.299 * Ir + 0.587 * Ig + 0.114 * Ib
    return Lw

def lwa_judge(image):
    Lw=get_illuminance(image)
    lwsize = np.shape(Lw)
    [m,n] = lwsize
    # log-average luminance
    Lwaver = np.exp(np.sum(np.sum(np.log(0.001 + Lw))) / (m * n))


    return Lwaver

if __name__ == '__main__':

    dir_path = r'img\car1'
    files = glob.glob(dir_path + '\*.jpg')
    for image_path in files:
        image = cv2.imread(image_path)
        lwaver = lwa_judge(image)
        print(lwaver)
