import re
import numpy as np
import cv2
import matplotlib.image as mpimg  
import os
import torch

#输入文件夹路径，输出压缩后的rgb
def getdata(path):
    data = []
    temp = os.listdir(path)
    m = len(temp)
    for i in range(m):
        img = cv2.imread('E:/python data/MNIST2/train/'+ str(i) +'.jpg')  #读取要预测的图片
        img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        img = cv2.resize(img, (64, 64))
        img = np.array(img)

        data.append(img)
        #data.append(img.reshape((-1,1)))

    data = np.squeeze(np.array(data))
    data = torch.from_numpy(data)
    return data


#输入标签文件，读出有效内容
def getlabels(path):
    f = open(path,encoding = 'utf-8')
    labels = []
    for line in f:
        #print(line)
        temp1 = re.search(r'-\d', line)
        temp2 = re.search(r'\.jpg', line)
        labels.append(int(temp1.group()[-1]))
    labels = (np.array(labels))
    labels = torch.from_numpy(labels)
    return labels


if __name__ == '__main__':
    data = (getdata('E:/python data/MNIST2/train'))
    labels = (getlabels('E:/python data/MNIST2/train.txt'))
    print((data).size())
    print((labels).size())