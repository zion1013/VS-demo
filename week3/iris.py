from  sklearn.datasets import load_iris

iris=load_iris()
x=iris.data
y=iris.target

#The total number of records in the dataset
print(f"The total number of records is: {len(y)}")

#The total number of different flowers
print(f"The total number of different flowers is: {len(x)}")

#The names of all different flowers
num=set(y)
print(f"The total number of different flower is: {len(num)}")



