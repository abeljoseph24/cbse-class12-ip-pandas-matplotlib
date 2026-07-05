import pandas as pd
l1 = [10,20,30]
df1=pd.DataFrame(l1,columns=['Nos.'],index=['I','II','III'])
#print(df1)

l2=[['Abel',1,17],['Bharat',2,17],['Aditya',3,18]]
df2=pd.DataFrame(l2,columns=['Name','No.','Age'],index=['A','B','C'])
#print(df2)

dict1={'Name':['Sanjay','Ravi','Raheem'],'Class':[12,12,12],'Percent':[78,89,87]}
df3=pd.DataFrame(dict1,index=[1,2,3])
#print(df3)

dict2={'Name':{1:'Sanjay',2:'Ravi',3:'Raheem'},'Class':{1:12,2:12,3:12},'Percent':{1:78,2:89,3:87}}
df4=pd.DataFrame(dict2)
#print(df4)

s1 = pd.Series(['Sanjay','Ravi','Raheem'])
s2 = pd.Series([12,12,12])
s3 = pd.Series([78,89,87])
dict3 = {'Name':s1,'Class':s2,'Percent':s3}
df5 = pd.DataFrame(dict3)
df5.loc[3]=['Abel',12,90]
#print(df5)

