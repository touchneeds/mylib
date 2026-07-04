import xlrd
#打开一个工作簿
work_book = xlrd.open_workbook('data1.xls')
#获取表单名字
sheet_name = work_book.sheet_names()
print(sheet_name)
#获取表单1
sheet_first = work_book.sheet_by_name(sheet_name[0])
#按行读取
nrows = sheet_first.nrows
for i in range(nrows):
    print(sheet_first.row_values(i)) 


#按列读取
ncols = sheet_first.ncols
for i in range(ncols):
    print(sheet_first.col_values(i))

#按单元格读取
print(sheet_first.cell_value(1, 1))
