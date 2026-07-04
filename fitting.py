from array import array
import numpy as np
import matplotlib.pyplot as plt
from numpy.lib.polynomial import polyfit
import mylib

x = mylib.Getxl_c('data1.xls',1,1)[1:]
y = mylib.Getxl_c('data1.xls',1,2)[1:]

#得出多项式
x = np.array(x).astype(np.int64)
y = np.array(y).astype(np.int64)

params = np.polyfit(x,y,3)
param_func = np.poly1d(params)

y_predict = param_func(x)

#绘图

plt.scatter(x,y)
plt.plot(x,y_predict)

plt.show()

