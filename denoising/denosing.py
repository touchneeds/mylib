# importing libraries
import numpy as np
import os
import cv2
import torch
from skimage.restoration import estimate_sigma

from matplotlib import pyplot as plt

path = r'img\psnr\8_iterations\11_0_.png'
path = path.replace('\\','/')
save_path = 'img/result/'
img = cv2.imread(path)
img = img[:,:,::-1]

sigma = estimate_sigma(img, multichannel=True, average_sigmas=True)
print(sigma)
dst = cv2.GaussianBlur(img ,(3,3),sigmaX=sigma, sigmaY=sigma )

dst = cv2.medianBlur(dst , 5)

# dst = cv2.fastNlMeansDenoisingColored(dst, None , 5 , 10 , 7 , 15 )
# dst = cv2.medianBlur(dst , 5)
# dst = cv2.medianBlur(dst , 7)

# ksize必须是大于1 奇数3\5\7\9\11

# dst = cv2.blur(img, (5,5))
# dst = cv2.GaussianBlur(img ,(5,5),sigmaX=1,sigmaY=1 )

cv2.imwrite(save_path+path.split('/')[-1], dst)

# 出图

plt.subplot( 121 ), plt.imshow(img)

plt.subplot( 122 ), plt.imshow(dst)

plt.show()


# import cv2
# import numpy as np
# # 灰度图像去噪
# def MeansDenoising(img,N,h,templateWindowSize,searchWindowSize):
#     dst = cv2.fastNlMeansDenoisingColored(img,N,h,h,templateWindowSize,searchWindowSize)
#     return dst
# # 回调函数，因为只能传一个参数，不方便，所以pass
# def nothing(pos):
#     pass
# #读取图片
# img = cv2.imread("img/1.jpg",1)
# # 创建老窗口
# cv2.namedWindow('OldImg')
# # 绑定老窗口和滑动条（滑动条的数值）
# cv2.createTrackbar('h', 'OldImg', 10, 100, nothing)
# cv2.createTrackbar('templateWindowSize', 'OldImg', 7, 100, nothing)
# cv2.createTrackbar('searchWindowSize', 'OldImg', 21, 100, nothing)
# while True:
#     # 提取滑动条的数值d
#     h = cv2.getTrackbarPos('h', 'OldImg')
#     templateWindowSize =cv2.getTrackbarPos('templateWindowSize', 'OldImg')
#     searchWindowSize = cv2.getTrackbarPos('searchWindowSize', 'OldImg')
#     N = None
#     # 滑动条数字传入函数img_dilated中，并且调用函数img_dilated
#     dilated = MeansDenoising(img,N,h,templateWindowSize,searchWindowSize)
#     # 绑定 img 和 dilated
#     result = np.hstack([img,dilated])
#     cv2.imshow('OldImg', result)
#     # 设置推出键
#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         break
# # 关闭窗口
# cv2.destroyAllWindows()
