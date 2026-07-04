import xlwt

head  = ['表头1', '表头2']

data = [
    ['一行一列', '一行二列'],
    ['二行一列', '二行二列'],
    ['三行一列', '三行二列'],
]
#创建一个工作簿
work_book = xlwt.Workbook(encoding='utf-8')
#添加一个表单sheet
sheet = work_book.add_sheet(sheetname='添加的第一个')
#写入表头
for i in range(len(head)):
    sheet.write(0,i,head[i])
#写入内容
for i in range(len(data)):
    for j in range(len(head)):
        sheet.write(i+1,j,data[i][j])

#保存
work_book.save('生成的excel.xls')