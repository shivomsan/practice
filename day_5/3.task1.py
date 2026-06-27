import numpy as np 
import matplotlib.pyplot as mat 

unit=np.arange(1000,18000,12)
mon=np.linspace(1,12, num=12)
unit_1=np.array([1500,1000,1200,1000,2000,1500,1000,1500,2000,2200,2300,1500])
unit_2=np.array([1200,2100,3500,1870,1560,1890,1780,2860,2100,2300,2400,1800])
unit_3=np.array([2500,2630,2140,3400,3600,2760,2980,3700,3540,1990,2340,2900])
unit_4=np.array([5200,5100,4550,5870,4560,4890,4780,5860,6100,8300,7300,7400])
unit_5=np.array([9200,6100,9550,8870,7760,7490,8980,9960,8100,10300,13300,14400])


#mat.plot(mon,unit) 
salesdata3=mat.plot(mon,unit_3, color='blue',marker='o')
salesdata4=mat.plot(mon,unit_4, color='green',marker='o')
salesdata5=mat.plot(mon,unit_5, color='red',marker='o')
salesdata2=mat.plot(mon,unit_2, color='purple',marker='o')
salesdata1=mat.plot(mon,unit_1,color='brown',marker='o')

mat.legend(['Face cream sales data', 'Face wash sales data',
            'Toothpaste sales data','Toothpaste sales data','Toothpaste sales data',
            'Toothpaste sales data'],loc= 'best')

mat.title("Sales data")
mat.xlabel("Months Number")
mat.ylabel("Sales units in number")
mat.show()