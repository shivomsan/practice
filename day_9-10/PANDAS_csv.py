import pandas as pd
dataset=pd.read_csv('countries_female_population.csv')
print(dataset)


# to read specified rows, we can use nrows(), this method takes exactly one integer value
import pandas as pd
p = pd.read_csv('countries_female_population.csv',nrows=(2),usecols=[1,2,3])
print(p)


# Print out first 4 observations
print(dataset[0:4])


# select specific dataset

print(dataset['country'])


# filter specific rows form dataset
print(dataset[dataset['population']>200])


print(dataset[(dataset["population"] == 200.4) | (dataset["population"] == 1357.0)])


'''Head()
# To see the first N rows of a DataFrame, use the head() method with the required number of rows as argument.'''

print(dataset.head(4))


'''#### tail()
* To see the last N rows of a DataFrame, use the tail() method with the required number of rows  as argument.'''

print(dataset.tail(10))

'''#### dtype()
* is used to return the data type of each column of dataframe'''

print(dataset.dtypes)

'''### loc and iloc:
**loc** is label-based, which means that we have to specify the name of the rows and columns that we need to filter out.

On the other hand, **iloc** is integer index-based. So here, we have to specify rows and columns by their integer index.'''

'''### iloc & loc: 

syntax:

       variable.loc [row no. , col no.]
               &
       variable.iloc[rows indices , col indices]
   '''
   
   
   # importing pandas and numpy
import pandas as pd
import numpy as np

# crete a sample dataframe
data = pd.DataFrame({
    'age' :     [ 10, 22, 13, 21, 12, 11, 17],
    'section' : [ 'A', 'B', 'C', 'B', 'B', 'A', 'A'],
    'city' :    [ 'Gurgaon', 'Delhi', 'Mumbai', 'Delhi', 'Mumbai', 'Delhi', 'Mumbai'],
    'gender' :  [ 'M', 'F', 'F', 'M', 'M', 'M', 'F'],
    'favourite_color' : [ 'red', np.NAN, 'yellow', np.NAN, 'black', 'green', 'red']
})

# view the data
print(data)

print(data.loc[0:5])


# select all rows with a condition

print(data.loc[data.gender == 'M'],data.loc[data.age >= 15])


# select with multiple conditions
print(data.loc[(data.age >= 12) & (data.gender == 'M')])

# select few columns with a condition
print(data.loc[(data.age >= 12), ['city', 'gender']]
)
# update a column with condition
data.loc[(data.age >= 12), ['section']] = 'M'
print(data)

#slice
print(data.loc[1:3])

# select rows with indexes
print(data.iloc[[0,2]])

# select rows with particular indexes and particular columns
print(data.iloc[[0,2],[1,3]]

,data.iloc[1:3,2:4])


'''Difference Between loc and iloc

1. iloc in Python
            we can use iloc in Python for selection. It is integer-location based and helps you            select by the position. So, if you want to find the row with index 5, iloc will show              you the fifth row of the data frame irrespective of its name or label. 
2. loc in Pandas
        You can use loc in Pandas to access multiple rows and columns by using labels; however,          you can use it with a boolean array as well. 

      If you use loc to find a row with index 5, you won’t get the fifth row with it. Instead,         you will only get the row which has the name ‘5’. '''
      
      
      
      #  REad CSV files as array

import pandas as pd
dataset=pd.read_csv('Position_Salaries.csv')
print(dataset)

s=dataset.iloc[0:8,0:2]
print(s)


r=dataset.loc[2,'Position']
print(r)


X=dataset.iloc[0:5,0:3].values            # Values is used to print all the values of the files
print(X)



import pandas as pd
import numpy as np
dataset=pd.read_csv('annual-enterprise-survey-2019-financial-year-provisional-size-bands-csv.csv')
print(dataset)




import pandas as pd
import numpy as np
dataset=pd.read_csv('countries_female_population.csv')
x=dataset.iloc[::,-1].values
y=dataset.iloc[::, -1].values
print(x)



dataset=pd.read_csv('Position_Salaries.csv',index_col=2,names=['a','b'])


print(dataset)


### Working with Missing Data in Pandas
'''1. Missing Data can occur when no information is provided for one or more items or for a whole      unit.
2. Missing Data is a very big problem in a real-life scenarios. 
3. Missing Data can also refer to as NA(Not Available) values in pandas. 
4. In DataFrame sometimes many datasets simply arrive with missing data, either because it exists    and was not collected or it never existed.
4. For Example, Suppose different users being surveyed may choose not to share their income, some    users may choose not to share the address in this way many datasets went missing.'''


#In Pandas missing data is represented by two value:

'''1. None: None is a Python singleton object that is often used for missing data in Python code.
2. NaN : NaN (an acronym for Not a Number), is a special floating-point value recognized by all      systems that use the standard IEEE floating-point representation'''

'''
Pandas treat None and NaN as essentially interchangeable for indicating missing or null values. 

There are several useful functions for detecting, removing, and replacing null values in Pandas 

DataFrame :
1. isnull()
2. notnull()
3. dropna()
4. fillna()
5. replace()
6. interpolate()'''


# importing pandas as pd
import pandas as pd
  
# importing numpy as np
import numpy as np
  
# dictionary of lists
dict = {'First Score':[100, 90, np.nan, 95],
        'Second Score': [30, 45, 56, np.nan],
        'Third Score':[np.nan, 40, 80, 98]}
  
# creating a dataframe from list
df = pd.DataFrame(dict)
  
print(df)




# using isnull() function  
print(df.isnull())


# creating bool series True for NaN values
bool_series = pd.isnull(data["Gender"])

# filtering data
# displaying data only with Gender = NaN
print(data[bool_series])



# importing pandas as pd
import pandas as pd
  
# importing numpy as np
import numpy as np
  
# dictionary of lists
dict = {'First Score':[100, 90, np.nan, 95],
        'Second Score': [30, 45, 56, np.nan],
        'Third Score':[np.nan, 40, 80, 98]}
  
# creating a dataframe using dictionary
df = pd.DataFrame(dict)
  
# using notnull() function 
print(df.notnull())



# importing pandas package 
import pandas as pd 
    
# making data frame from csv file 
data = pd.read_csv("employees.csv") 
    
# creating bool series True for NaN values 
bool_series = pd.notnull(data["Gender"]) 
    
# filtering data 
# displayind data only with Gender = Not NaN 
print(data[bool_series] )



### Fill the missing values


# importing pandas as pd
import pandas as pd
  
# importing numpy as np
import numpy as np
  
# dictionary of lists
dict = {'First Score':[100, 90, np.nan, 95],
        'Second Score': [30, 45, 56, np.nan],
        'Third Score':[np.nan, 40, 80, 98]}
  
# creating a dataframe from dictionary
df = pd.DataFrame(dict)
  
print(df)


# filling missing value using fillna()  
print(df.fillna(9))



# importing pandas as pd
import pandas as pd
  
# importing numpy as np
import numpy as np
  
# dictionary of lists
dict = {'First Score':[100, 90, np.nan, 95],
        'Second Score': [30, 45, 56, np.nan],
        'Third Score':[np.nan, 40, 80, 98]}
  
# creating a dataframe from dictionary
df = pd.DataFrame(dict)
print(df)


# filling a missing value with
# previous ones  
#pad (ffill) or backfill (bfill)
print(df.fillna(method ='ffill'))


# importing pandas as pd
import pandas as pd

# importing numpy as np
import numpy as np

# dictionary of lists
dict = {'First Score':[100, 90, np.nan, 95],
        'Second Score': [30, 45, 56, np.nan],
        'Third Score':[np.nan, 40, 80, 98]}

# creating a dataframe from dictionary
print(df = pd.DataFrame(dict))

# filling null value using fillna() function
print(df.fillna(method ='bfill')
)

print(df['Second Score'].fillna(method ='bfill'))


# importing pandas package 
import pandas as pd 
    
# making data frame from csv file 
data = pd.read_csv("employees.csv")
  
# Printing the first 10 to 24 rows of
# the data frame for visualization   
print(data[10:25])


# importing pandas package 
import pandas as pd 
    
# making data frame from csv file 
data = pd.read_csv("employees.csv") 
  
# filling a null values using fillna() 
data["Gender"].fillna("No Gender",inplace=True) 
  
print(data)


#Filling a null values using replace() method

# importing pandas package 
import pandas as pd 
import numpy as np   
# making data frame from csv file 
data = pd.read_csv("employees.csv")
  
# Printing the first 10 to 24 rows of
# the data frame for visualization   
print(data[10:25])


# importing pandas package 
import pandas as pd 
    
# making data frame from csv file 
data = pd.read_csv("employees.csv") 
    
# will replace  Nan value in dataframe with value 78 
print(data.replace(to_replace = np.nan, value = 78))


'''# Dropping missing values using dropna()
# In order to drop a null values from a dataframe, we used dropna() function this function drop Rows/Columns of datasets with Null values in different ways.

# Dropping rows with at least 1 null value.'''

# importing pandas as pd
import pandas as pd
  
# importing numpy as np
import numpy as np
  
# dictionary of lists
dict = {'First Score':[100, 90, np.nan, 95],
        'Second Score': [30, np.nan, 45, 56],
        'Third Score':[52, 40, 80, 98],
        'Fourth Score':[np.nan, np.nan, np.nan, 65]}
  
# creating a dataframe from dictionary
df = pd.DataFrame(dict)
    
print(df)



#Now we drop rows with at least one Nan value (Null value)

# importing pandas as pd
import pandas as pd
  
# importing numpy as np
import numpy as np
  
# dictionary of lists
dict = {'First Score':[100, 90, np.nan, 95],
        'Second Score': [30, np.nan, 45, 56],
        'Third Score':[52, 40, 80, 98],
        'Fourth Score':[np.nan, np.nan, np.nan, 65]}
  
# creating a dataframe from dictionary
df = pd.DataFrame(dict)
print(df)



#Now we drop a rows whose all data is missing or contain null values(NaN)

# importing pandas as pd
import pandas as pd
  
# importing numpy as np
import numpy as np
  
# dictionary of lists
dict = {'First Score':[100, np.nan, np.nan, 95],
        'Second Score': [30, np.nan, 45, 56],
        'Third Score':[52, np.nan, 80, 98],
        'Fourth Score':[np.nan, np.nan, np.nan, 65]}
  
df = pd.DataFrame(dict)
  
print(df)


# using dropna() function  
print(df.dropna())


# using dropna() function    
# how={ 'any', 'all', }, how='any': drop the r/c if any value is missing
#                          how='all': drops the r/c if values are missing
print(df.dropna(how = 'all')
)

#Dropping columns with at least 1 null value.

# importing pandas as pd
import pandas as pd
   
# importing numpy as np
import numpy as np
   
# dictionary of lists
dict = {'First Score':[100, np.nan, np.nan, 95],
        'Second Score': [30, np.nan, 45, 56],
        'Third Score':[52, np.nan, 80, 98],
        'Fourth Score':[60, 67, 68, 65]}
  
# creating a dataframe from dictionary 
df = pd.DataFrame(dict)
     
print(df)



#Now we drop a columns which have at least 1 missing values

# importing pandas as pd
import pandas as pd
   
# importing numpy as np
import numpy as np
   
# dictionary of lists
dict = {'First Score':[100, np.nan, np.nan, 95],
        'Second Score': [30, np.nan, 45, 56],
        'Third Score':[52, np.nan, 80, 98],
        'Fourth Score':[60, 67, 68, 65]}
  
# creating a dataframe from dictionary  
print(df = pd.DataFrame(dict)
  )
# using dropna() function    

# axis: { 0 or index, 1 or column}
# if 0 drops rows with null values
# if 1 drops columns with null values
print(df.dropna(axis = 1)
)

#Using interpolate() function to fill the missing values using linear method.

# importing pandas as pd 
import pandas as pd 
    
# Creating the dataframe  
df = pd.DataFrame({"A":[12, 4, 5, None, 1], 
                   "B":[None, 2, 54, 3, None], 
                   "C":[20, 16, None, 3, 8], 
                   "D":[14, 3, None, None, 6]}) 
    
# Print the dataframe 
print(df) 

'''df.interpolate(
    method='linear',
    axis=0,
    limit=None,
    inplace=False,
    limit_direction='forward',
    limit_area=None,
    downcast=None,
    **kwargs,
)'''
print(df.interpolate())



#importing pandas as pd
import pandas as pd
#importing numpy as np
import numpy as np
#creating the DataFrame
df = pd.DataFrame([(0.0, np.nan, -1.0, 1.0),(np.nan, 2.0, np.nan, np.nan),
                   (2.0, 3.0, np.nan, 9.0)],columns=list('abcd'))
print(df)

df.interpolate(method='linear', limit_direction='forward')



#importing pandas as pd
import pandas as pd
#importing numpy as np
import numpy as np
#creating the DataFrame
df = pd.DataFrame([(0.0, np.nan, -1.0, 1.0),(12, 2.0, np.nan,
                    np.nan),(np.nan, 3.0,45 , 9.0),(23,5,76,8)],columns=list('abcd'))
print(df)


print(df.interpolate(method='polynomial', limit_direction='backward',order=2))