import pandas as pd
sales_items = {'item_category':['Food','Drink','Food','Drink','Sweet','Food','Drink'],'item_name':['Maggi','Fruity','Burger','Pepsi','Chocolates','Pizza','Coke'],'sales_expenditure':[50,20,150,30,10,200,30]}
sales_quarterly=pd.DataFrame(sales_items,index=['A','B','C','D','E','F','G'])
print(sales_quarterly)
groupdf=sales_quarterly.groupby('item_category')
print(groupdf['sales_expenditure'].sum())