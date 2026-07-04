import json
from glob import glob

video_path = "/media/tracking424/kongshuaibing/datasets/NAT2021/NAT2021_test/NAT2021L/data_seq"
anno_path = "/media/tracking424/kongshuaibing/datasets/NAT2021/NAT2021_test/NAT2021L/anno"
att_path = "/media/tracking424/kongshuaibing/datasets/NAT2021/NAT2021_test/NAT2021L/anno/att"
json_file = './NAT2021L.json'

seqs = sorted(glob(video_path + "/*"))
annos = sorted(glob(anno_path + "/*.txt"))

def dict2json(file_name,the_dict):
    '''
    将字典文件写如到json文件中
    :param file_name: 要写入的json文件名(需要有.json后缀),str类型
    :param the_dict: 要写入的数据，dict类型
    :return: 1代表写入成功,0代表写入失败
    '''
    try:
        json_str = json.dumps(the_dict,indent=4)
        with open(file_name, 'w') as json_file:
            json_file.write(json_str)
        return 1
    except:
        return 0

json_dic = {}
# attributions = ['background clutter','camera motion','object motion','small object','illumination variations','object blur','scale variations','long-term tracking','large occlusion']
# attributions = ['VC','FM','LR','OCC','IV']
attributions = ['ratio change', 'background clutter', 'camera motion', 'fast motion', 'partial occlusion', 'full occlusion', 'out-of-view', 'scale variation','similar object', 'viewpoint change', 'illumination variation','low ambient intensity']

# 'ratio change', 'background clutter', 'camera motion', 'fast motion', 'partial occlusion', 'full occlusion', 'out-of-view', 'scale variation','similar object', 'viewpoint change', 'illumination variation','low ambient intensity'

for seq_path in seqs:
    seq_path = seq_path.replace('\\', '/')
    seq_name = seq_path.split('/')[-1]
    video_dir = seq_name
    anno_file_path = glob(anno_path + "/{}.txt".format(seq_name))[0]
    att_file_path = glob(att_path + "/{}.txt".format(seq_name))[0]
    print(anno_file_path)
    gts = []
    atts = []
    with open(anno_file_path,"r") as f:
        strs = f.readlines()
        for str in strs:

            if ',' in str:
                gt = str.split(',')
            elif str == '\n':
                pass
            else:
                print(str)
                gt = str.split('\t')
            gt_float = map(float, gt)
            gt = list(gt_float)
            gts.append(gt)
    with open(att_file_path,"r") as f:
        strs = f.readlines()
        atts_ = strs[0].split(',')
        atts_ = map(int, atts_)
        atts_ = list(atts_)
    for i in range(len(atts_)):
        if atts_[i]:
            atts.append(attributions[i])
    init_rect = gts[0]      

    img_names = glob(seq_path + "/*jpg")
    
    img_names = ["{}/".format(seq_name) + x.split("/")[-1] for x in img_names]
    img_names = sorted (img_names)

    # json_dic[seq_name] = {'video_dir':video_dir,
    #                       'init_rect':init_rect,
    #                       'img_names':img_names,
    #                       'gt_rect':gts,
    #                       "attr": atts}
    json_dic[seq_name] = {'video_dir':video_dir,
                        'init_rect':init_rect,
                        'img_names':img_names,
                        'gt_rect':gts,
                        "attr": atts}


res = dict2json(json_file, json_dic)
if(res):
    print("json file write successfully!")
else:
    print("json file write failed!")

   
