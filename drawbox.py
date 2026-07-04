from re import I
from tracemalloc import stop
import cv2
import os
from cv2 import imread                
from cv2 import imshow
from cv2 import waitKey
from cv2 import rectangle
from cv2 import split
from matplotlib.font_manager import json_load                  
sequence = 'building_2'                                                                     
boxtxt = sequence + '.txt'               
# boxtxt = 'groundtruth_rect.txt'
# imgpath = os.path.join(r'E:\datasets\OTB2015-python\OTB100', sequence ,'img')                 
# boxpath =  os.path.join(r"C:\Users\pc\Desktop\results" ,boxtxt)  


imgpath = os.path.join(r'G:\datasets\DarkTrack\data_seq', sequence)                 
# boxpath =  os.path.join(r"/media/tracking424/Yangzhe/Tracking/testing_dataset/DarkTrack/anno" ,boxtxt)  
boxpath =  os.path.join(r"G:\code\results\DarkTrack2021\siamrpn_alex_dwxcorr_SCT" ,boxtxt)  




# imgpath = os.path.join(r'/media/tracking424/Yangzhe/Tracking/testing_dataset/UAVDark135_TSP_out/Sequences', sequence)                                 
# boxpath =  os.path.join(r"/media/tracking424/Yangzhe/Tracking/testing_dataset/UAVDark135_TSP_out/anno_revise" ,boxtxt)  


# boxpath =  os.path.join(r"C:\Users\pc\Desktop\gt" ,boxtxt) 

def rdimg(path):
    
    # dirlist = os.listdir(path)
    # dir = []
    # for i in dirlist:
    #     if(os.path.isdir(os.path.join(path, i)) ):
    #         dir.append(i)

    dirlist = os.listdir(path)
    dirlist.sort()               
    img = []
    imgpath = []
    for i in dirlist:
        temp = imread(os.path.join(path, i))
        img.append(temp)
        imgpath.append(os.path.join(path, i))

    return img



def show(path):
    imglist = rdimg(path)
    for i in imglist:

        imshow(path,i)
        
        
def getbox(path):

    # dirlist = os.listdir(path)
    # dir = []
    # for i in dirlist:
    #     if(os.path.isdir(os.path.join(path, i)) == False):
    #         dir.append(i)
    # txtpath = os.path.join(path,dir[0])

    f = open(path, 'r')
    txt = f.read()
    txt = txt.split( )
    f.close()

    return txt


def drawbox(img, box):
    for img, box in zip(img, box):
        box = box.split(',')
        try:       
            (cx, cy, w, h) = (float(box[0]),float(box[1]),float(box[2]),float(box[3]))
             
            x, y ,w ,h = cx, cy, w, h

            #中心左上-》左上右下
            # (lx, ly, rx, ry) = (x-0.5*w, y-0.5*h, x+0.5*w, y+0.5*h)
            
            #中心长宽-》左上右下
            (lx, ly, rx, ry) = (cx,cy,cx+w,cy+h) 


            print(lx, ly, rx, ry)
            # (lx, ly, rx, ry) = (x,y,w,h)
            point1 = (int(lx), int(ly))                    
            point2 = (int(rx), int(ry))                                                                                   
            
            Color = (0, 255, 255)
            cv2.rectangle(img, point1, point2, Color, 1)
        except:
            pass
        finally:
            imshow('test', img)
            k = cv2.waitKey(0)

        if k == ord('q'):     #按q退出
            break


if __name__ == "__main__":
    drawbox(rdimg(imgpath), getbox(boxpath))
    #imgpath为图片文件夹目录，boxpath为txt文件所在文件夹目录