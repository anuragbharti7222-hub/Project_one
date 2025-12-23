import pandas as pd
data = pd.read_csv("C:/Users/ANURAG/Desktop/Techinca Training/project.csv")
data.to_csv("C:/Users/ANURAG/Desktop/Techinca Training/project.csv",index=False)
print(data)
print(data.head(20))
print(data.tail(3))
print(data.info())
print(data.describe())
print(data.isnull().head(10).sum())
print(data.isnull().sum())
print(data.duplicated())
print(data["route_id"].duplicated())
print(data["traffic_pattern"].duplicated().sum())
print(data.drop_duplicates("route_id"))
print(data.isnull().sum())
import numpy as np
data.to_csv("C:/Users/ANURAG/Desktop/Techinca Training/project.csv",index=False)
print(data.replace(np.nan,"sai"))
data.to_csv("C:/Users/ANURAG/Desktop/Techinca Training/project.csv",index=False)
print(data)

data["fuel_usage_liters"] = data["fuel_usage_liters"].replace(np.nan,15)
data.to_csv("C:/Users/ANURAG/Desktop/Techinca Training/project.csv",index=False)
print(data.head(15))
print(data["fuel_usage_liters"].mean())
data["fuel_usage_liters"] = data["fuel_usage_liters"].replace(np.nan,7.48)
print(data.head(15))
print(data.fillna(method = "ffill"))
data.loc[(data["delay_minutes"]==0),"Time_conditions"] = "no delay"
data.loc[(data["delay_minutes"]<2),"Time_conditions"] = "some delay"
data.loc[(data["delay_minutes"]<5),"Time_conditions"] = "moderate"
data.loc[(data["delay_minutes"]<10),"Time_conditions"] = "bad"
data.loc[(data["delay_minutes"]>10),"Time_conditions"] = "non tolerable"
print(data.head(50))
data.to_csv("C:/Users/ANURAG/Desktop/Techinca Training/project.csv",index=False)
data.loc[(data["fuel_usage_liters"]==0),"Expence"] = "profit"
data.loc[(data["fuel_usage_liters"]<5),"Expence"] = "less lose"
data.loc[(data["fuel_usage_liters"]>5),"Expence"] = "much lose"
print(data.head(20))
data.to_csv("C:/Users/ANURAG/Desktop/Techinca Training/project.csv",index=False)
data.loc[(data["avg_speed_kmph"]<40),"Traffic_chalan"] = "not issued"
data.loc[(data["avg_speed_kmph"]>40 ),"Traffic_chalan"] = "issued 1000"


print(data.head(10).tail(20))
data.to_csv("C:/Users/ANURAG/Desktop/Techinca Training/project.csv",index=False)
print(data.fillna(method = "bfill"))
print(data.head(20))
data.to_csv("C:/Users/ANURAG/Desktop/Techinca Training/project.csv",index=False)
print(data.replace(np.nan,"sai"))
print(data.head(20))
data.to_csv("C:/Users/ANURAG/Desktop/Techinca Training/project.csv",index=False)
print(data.replace(np.nan,"sai"))
print(data)
data.to_csv("C:/Users/ANURAG/Desktop/Techinca Training/project.csv",index=False)
print(data.fillna("sai"))
print(data)
data.to_csv("C:/Users/ANURAG/Desktop/Techinca Training/project.csv",index=False)
print(data.fillna("sai"))
print(data)
gp = data.groupby("route_id").agg({"avg_speed_kmph":"max"})
print(gp)

data.to_csv("C:/Users/ANURAG/Desktop/Techinca Training/project.csv",index=False)
gp = data.groupby("route_id").agg({"avg_speed_kmph":"min"})
print(gp)

data.to_csv("C:/Users/ANURAG/Desktop/Techinca Training/project.csv",index=False)
gp = data.groupby("route_id").agg({"avg_speed_kmph":"mean"})
print(gp)

data.to_csv("C:/Users/ANURAG/Desktop/Techinca Training/project.csv",index=False)
data.loc[(data["route_efficiency_percent"]<50),"street_type"] = "local"
data.loc[(data["route_efficiency_percent"]>50),"street_type"] = "highway"
print(data.head(20))
data.to_csv("C:/Users/ANURAG/Desktop/Techinca Training/project.csv",index=False)

df = pd.DataFrame(data)
# print(df)
# print (df.pivot_table(index="route_id",columns="traffic_pattern",values="avg_speed_kmph"))

import matplotlib.pyplot as plt
data.to_csv("C:/Users/ANURAG/Desktop/Techinca Training/project.csv",index=False)
df = pd.DataFrame(data)
color = ["red","green","blue","orange","pink"]
plt.bar(df["route_id"].astype(str),df["avg_speed_kmph"],color = color[:len(df["route_id"])])
data.to_csv("C:/Users/ANURAG/Desktop/Techinca Training/project.csv",index=False)

plt.xlabel("route_id",fontsize = 15)
plt.ylabel("avg_speed_kmph",fontsize = 15)
plt.title("street no. with average speed",fontsize = 20)

plt.show()

plt.bar(df["street_type"].astype(str),df["delay_minutes"],color="green")
data.to_csv("C:/Users/ANURAG/Desktop/Techinca Training/project.csv",index=False)
plt.xlabel("street type",fontsize = 20)
plt.ylabel("delay minutes",fontsize = 20)
plt.title("delay time with street",fontsize = 30)
plt.show()

df = df.head(50)
plt.plot(df["street_type"].astype(str),df["delay_minutes"],color="orange",marker = "D", ls = "--" )
data.to_csv("C:/Users/ANURAG/Desktop/Techinca Training/project.csv",index=False)
plt.xlabel("street type",fontsize = 20)
plt.ylabel("delay minutes",fontsize = 20)
plt.title("delay time with street",fontsize = 30)
plt.show()

df = df.head(50)
plt.scatter(df["street_type"].astype(str),df["delay_minutes"],color="orange",marker = "D", ls = "--" )
data.to_csv("C:/Users/ANURAG/Desktop/Techinca Training/project.csv",index=False)
plt.xlabel("street type",fontsize = 20)
plt.ylabel("delay minutes",fontsize = 20)
plt.title("delay time with street",fontsize = 30)
plt.show()


df = df.head(10)

gp = df.groupby("street_type")["avg_speed_kmph"].mean()
c = ["orange","green"]
ex = [0,0.1]
plt.pie(gp.values,labels = gp.index,colors = c ,explode = ex,autopct="%1.1f%%",startangle=90)
data.to_csv("C:/Users/ANURAG/Desktop/Techinca Training/project.csv",index=False)

plt.title("  percentage of roads used by people",fontsize = 30)
plt.show()


df = df.head(10)

gp = df.groupby("street_type")["avg_speed_kmph"].mean()
c = ["orange","green"]
ex = [0,0.1]
plt.pie(gp.values,labels = gp.index,colors = c ,explode = ex,autopct="%.2f",startangle=90,shadow = True)
data.to_csv("C:/Users/ANURAG/Desktop/Techinca Training/project.csv",index=False)

plt.title("  percentage of roads used by people",fontsize = 30)
plt.show()


import matplotlib.pyplot as plt
data.to_csv("C:/Users/ANURAG/Desktop/Techinca Training/project.csv",index=False)
df = pd.DataFrame(data)
plt.boxplot(df["delay_minutes"])
plt.title("boxplot for delay time",fontsize = 15)
plt.ylabel("time(minutes)",fontsize = 10)
plt.show()


import matplotlib.pyplot as plt
data.to_csv("C:/Users/ANURAG/Desktop/Techinca Training/project.csv",index=False)
df = pd.DataFrame(data)
plt.boxplot(df["avg_speed_kmph"])
plt.title("Boxplot of Average Speed")
plt.ylabel("Speed (kmph)")
plt.show()
