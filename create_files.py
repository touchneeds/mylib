from ast import arg
import os 
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--path', type=str, default='E:\孔亚琼\第三届全国大学生语言文字能力大赛\申报表\第三届全国大学生语言文字能力大赛申报表  孔亚琼')
parser.add_argument('--total_num', type=int, default=22)
args = parser.parse_args()

total_num = args.total_num
path = args.path

dirlist = os.listdir(path)
dirlist_num = []
front = '第三届全国大学生语言文字能力大赛申报表'
for dir in dirlist:
    dirlist_num.append(dir.split('表')[1].split('.')[0])

strat_file = os.path.join(path,front + max(dirlist_num) + '.docx')

test = None
with open(strat_file,"rb") as file:
    test = file.read()

for num in range(total_num + 1):
    if num > int(max(dirlist_num)):
        new_file = os.path.join(path,front + str(num) + '.docx')
        with open(new_file,"wb") as file:
            file.write(test)


