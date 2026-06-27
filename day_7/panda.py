'''pandas

1.pandas data frame is two dimension
2.mutable
3.heterogenous,tabular, data structure 
4.its similar to spread sheet and sql table


Different ways to use pandas data frame
1.create empty dataframe
2.create data from list
3. "      "    "    list to list 
4. "      "     "   directory'''



  
'''series:one dimensionsal like array

syntax: pandas.series(data="  ",index="  ",name="  ")'''


import pandas as pd 
list = [3,5,6,2,5,6]
var = pd.Series(list ,index=["a","b","c","d","e","f"] ,dtype="int" ,name="First Series")
print(var)
 


# empty series

empty_series=pd.Series([])
print(empty_series)


#      dataframe


df=pd.DataFrame([10,20,30,50,40,20],index=[1,2,3,4,5,6],columns=["Number"])
print(df)



#   multiple series dataframe 

lst=[[1,2,3,6,5,4],[2,5,6,3,6,3]]
var=pd.DataFrame(lst,index=[1,2],columns=[1,2,3,4,5,6])
print(var)