#coding:utf-8

import cv2
import os
from cv2 import imread                
from cv2 import imshow
import glob
                 
sequence = 'Skating2-1' 
sequence = 'BlurCar2'                                                
sequence = 'Human8'                                          
            
boxtxt = 'groundtruth_rect.txt'
imgdir = os.path.join(r'E:\datasets\OTB2015-python\OTB100', sequence ,'img')                 
# boxpath =  os.path.join(r"C:\Users\pc\Desktop\results" ,boxtxt)  
boxpath =  os.path.join(r"E:\datasets\OTB2015-python\OTB100", sequence ,boxtxt) 

savepath = r'/home/tracking424/kongshuaibing/code/mylib/draw/imgs'

colors = [(0, 255, 0),(0, 0, 255),(255, 255, 0),(255, 0, 0),(255, 0, 255),(0, 255, 255),
    (0, 165, 255),(128, 0, 128),(255, 192, 203),(203, 192, 255),(128, 128, 128),(0, 255, 127)
    ]
colorname =['绿','红','青','蓝','黄','橙','紫','粉红','棕色','灰色','青绿']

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

                Color = colors[num]
                cv2.rectangle(img, point1, point2, Color, 2)
            except:
                pass
            
            if num == (type_num - 1):

                if not os.path.exists(savepath +'/' + dataset + '/' + imgdir.split('/')[-1] ):
                    os.makedirs(savepath +'/' + dataset + '/' + imgdir.split('/')[-1])

                #以文件名标注当前帧数
                imglist = os.listdir(imgdir)
                imglist.sort()
                imgname = imglist[frame]
                frame_label = imgname.split('.')[0]
            

                position = (20,80)  #左下角坐标
                framescale = 2
                textthickness = 2

                # position = (40,140)  #左下角坐标
                # framescale = 4
                # textthickness = 3
               
                cv2.putText(img, frame_label, position, cv2.FONT_HERSHEY_SIMPLEX, framescale, (0,0,255), textthickness)
                
                #画标注
                (h, w,_) = img.shape
                
                x = int(w*0.85)
                y = int(h*0.03)
                lenth = int(w*0.04)
                distance = int(h*0.03)

                textscale = 1
                linethickness = 3
                textthickness = 2

                # textscale = 2
                # linethickness = 6
                # textthickness = 3

                draw_label = False
                draw_label = True
                if draw_label:
                    for i,method in enumerate(allmethods):
                        cv2.line(img, (x,y),(x+lenth, y),color=colors[i], thickness=linethickness)
                        cv2.putText(img, method, (x+lenth+10, y+int(distance*0.5)), cv2.FONT_HERSHEY_SIMPLEX, textscale, (255,255,255), textthickness)
                        y += distance


                cv2.imwrite(savepath +'/' + dataset + '/' + imgdir.split('/')[-1] + '/'+ imgname , img)
            

                show = False
                show = True
                if show:
                    # 可视化
                    cv2.namedWindow('test',cv2.WINDOW_NORMAL)
                    imshow('test', img)
                    
                    k = cv2.waitKey(0)
                    if k == ord('q'):
                        exit(0)

if __name__ == "__main__":

    methods =['SiamRPN','SiamRPN++','SiamAPN','SiamAPN++','ours_resnet','HiFT','SiamBAN','SiamCAR','UDAT-CAR','UDAT-BAN']


    # dataset = 'UAVDark135'         
    # sequence = 'bike6'
    # sequence = 'car_l3'
    # sequence = 'car_l5'
    # sequence = 'group1'
    # sequence = 'running'


    dataset = 'DarkTrack2021'
    # sequence = 'person_17'
    # sequence = 'person_22'
    sequence = 'person_24'                  
    # sequence = 'bus_2'         


    # dataset = 'NAT2021L'
    # sequence = 'N08003'


    draw_att = False
    draw_gt = False
    draw_att = True
    draw_gt = True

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
    allmethods = []

    if draw_gt:
        box = getbox(gtpath)
        allbox.append(box)
        allmethods.append('gt')

    if draw_att:
        i = 1
        
        for path in boxpath[:]:
            method = path.split('/')[-2]
            
            if method in methods:
                print(method, colors[i])  
                i += 1
                box = getbox(path)
                allbox.append(box)
                allmethods.append(method)

    drawbox(rdimgdir(imgdir), allbox[:])
    
    #imgpath为图片文件夹目录，boxpath为txt文件所在文件夹目录