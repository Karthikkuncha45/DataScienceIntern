from pandas import DataFrame
lst1=[1,2,3,4,5]
lst2=['a','b','c','d','e']
lst3=['a1','b2','c3','d4','e5']
data={"Name":lst1,"Price:":lst2,"ratings:":lst3}
df=DataFrame(data)
print(df)
