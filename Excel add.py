import xlrd
import xlwt
from xlutils.copy import copy


infors = [
    ['3行1列','3行2列'],
    ['4行1列','4行2列'],
    ['5行1列','5行2列'],
]
#打开工作簿
work_book = xlrd.open_workbook('生成的excel.xls')
#读取出里边的行数
sheet_names = work_book.sheet_names()
sheet_first = work_book.sheet_by_name(sheet_names[0])
nrows = sheet_first.nrows
#将xlrd的workbook编程xlwt  workbook对象
work_book = copy(work_book)
#写入信息
new_sheet = work_book.get_sheet(0)
#写入的行数
i = nrows
for item in infors:
    for j in range(sheet_first.ncols):
        new_sheet.write(i,j,item[j])
    #写完一行，行数加1
    i+=1
work_book.save('追加的excel.xls')
