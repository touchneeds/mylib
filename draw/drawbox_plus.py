#coding:utf-8

import cv2
import os
from cv2 import imread                
from cv2 import imshow
from cv2 import waitKey
from cv2 import rectangle
from cv2 import split
import glob
                 
sequence = 'Skating2-1' 
sequence = 'BlurCar2'                                                
sequence = 'Human8'                                          
            
boxtxt = 'groundtruth_rect.txt'
imgdir = os.path.join(r'E:\datasets\OTB2015-python\OTB100', sequence ,'img')                 
# boxpath =  os.path.join(r"C:\Users\pc\Desktop\results" ,boxtxt)  
boxpath =  os.path.join(r"E:\datasets\OTB2015-python\OTB100", sequence ,boxtxt) 

savepath = r'/home/tracking424/kongshuaibing/code/mylib/draw/imgs'

color = [(0, 255, 0),(0, 0, 255),(255, 255, 0),(255, 0, 0),(255, 0, 255),(0, 255, 255),
    (255, 165, 0),(128, 0, 128),(255, 192, 203),(165, 42, 42),(128, 128, 128),(0, 255, 127)
    ]
colorname =['绿','红','黄','蓝','品红','蓝绿','橙色','紫色','粉红','棕色','灰色','青绿']

def rdimgdir(path):
    
    dirlist = os.listdir(path)
    dirlist.sort()
    img = []
    imgpath = []
    for i in dirlist:
        imgpath.append(os.path.join(path, i))

    return imgpath
        
def getbox(path):

    f = open(path, 'r')
    txt = f.read()
    txt = txt.split( )
    f.close()

    return txt

def drawbox(allimgpath, allbox):

    type_num = len(allbox)

    for frame in range(len(allimgpath)):
        imgori = imread(allimgpath[frame])

        img = imgori
        for num in range(type_num):
            box = allbox[num][frame]

            box = box.split(',')
            (cx, cy, w, h) = (float(box[0]),float(box[1]),float(box[2]),float(box[3]))
            print(cx, cy, w, h)
            x, y ,w ,h = cx, cy, w, h
            # (lx, ly, rx, ry) = (x-0.5*w, y-0.5*h, x+0.5*w, y+0.5*h)
            # 中心左上-》左上右下
            (lx, ly, rx, ry) = (cx,cy,cx+w,cy+h)

            try:
                point1 = (int(lx), int(ly))
                point2 = (int(rx), int(ry))

                Color = color[num]
                cv2.rectangle(img, point1, point2, Color, 2)
            except:
                pass
            
            if num == (type_num - 1):

                if not os.path.exists(savepath +'/' + imgdir.split('/')[-1]):
                    os.makedirs(savepath +'/' + imgdir.split('/')[-1])

                #以文件名标注当前帧数
                imglist = os.listdir(imgdir)
                imglist.sort()
                imgname = imglist[frame]
                frame_label = 'f' + imgname.split('.')[0]

                cv2.putText(img, frame_label, (20,80), cv2.FONT_HERSHEY_SIMPLEX, 2, (0,0,255), 5)
                cv2.imwrite(savepath +'/' + imgdir.split('/')[-1] + '/'+ imgname , img)
            
                show = False
                show = True
                if show:
                    # 可视化
                    imshow('test', img)
                    k = cv2.waitKey(0)
                    if k == ord('q'):
                        exit(0)

if __name__ == "__main__":

    dataset = 'UAVDark135'         
    sequence = 'bike6'
    sequence = 'car_l3'
    # sequence = 'car_l5'
    # sequence = 'group1'
    # sequence = 'running'                             

    draw_att = False
    draw_gt = False
    draw_att = True
    draw_gt = True

    # dataset = 'DarkTrack2021'
    # sequence = 'person_17'

    # dataset = 'NAT2021L'
    # sequence = 'N08003'

    boxtxt = sequence + '.txt'
    imgdir = ''

    boxdir = os.path.join('./results', dataset)
    datasetsdir = '/media/tracking424/Yangzhe/Tracking/testing_dataset'
    gtpath =  os.path.join(datasetsdir,dataset,'anno' ,boxtxt)

    if 'DarkTrack' in dataset:           
        imgdir = os.path.join(datasetsdir,'DarkTrack2021/data_seq')

    elif 'UAVDark135' in dataset:
        imgdir = os.path.join(datasetsdir,'UAVDark135/UAVDark135_TSP_out/Sequences')
        gtpath =  os.path.join(datasetsdir,dataset,'UAVDark135_TSP_out/anno_revise' ,boxtxt)
    
    elif 'UAVDark70' in dataset:
        imgdir = os.path.join(datasetsdir,'UAVDark70/Seq')
        gtpath =  os.path.join(datasetsdir,dataset,'anno' ,boxtxt)

    elif 'NAT2021' in dataset:
        imgdir = os.path.join(datasetsdir,'NAT2021/NAT2021_test/NAT2021/data_seq')

    elif 'NAT2021L' in dataset:
        imgdir = os.path.join(datasetsdir,'NAT2021/NAT2021_test/NAT2021L/data_seq')

    imgdir = os.path.join(imgdir, sequence)
    box = []

    boxpath = glob.glob(boxdir + '/*/' + boxtxt) 
    boxpath.sort()
    boxpath.reverse()

    allbox = []

    if draw_gt:
        box = getbox(gtpath)
        allbox.append(box)

    if draw_att:
        i = 1
        for path in boxpath[:]:
            print(path.split('/')[-2],color[i])  
            i += 1
            box = getbox(path)
            allbox.append(box)
                         
    drawbox(rdimgdir(imgdir), allbox[:])
    
    #imgpath为图片文件夹目录，boxpath为txt文件所在文件夹目录