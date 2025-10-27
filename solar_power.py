import pandas as pd
import numpy as np
import scipy.stats as sc
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_excel(r"D:\Solar Power\Inverter dataset1.xlsx")

data.info()
data_numeric = data.select_dtypes(exclude = ['object'])
data_numeric
data_numeric.drop(['DATE/TIME'],axis=1,inplace=True)

print("mean of the data")
data_numeric.mean()

print("mode of the data")
data_numeric.mode()

print("median of the data")
data_numeric.median()

print("standard deviation of the data")
data_numeric.std()

print("Variance of the data")
data_numeric.var()

print("Skewness of the data")
data_numeric.skew()

print("Kurtosis of the data")
data_numeric.kurtosis()


plt.hist(data_numeric['UNIT1 INV1 Power'], color='red')

plt.hist(data_numeric['UNIT1 INV2 Power'], color='yellow')

plt.hist(data_numeric['UNIT2 INV1 Power'], color='blue')

plt.hist(data_numeric['UNIT2 INV2 Power'], color='green')

sns.boxplot(data_numeric['UNIT1 INV1 Power'])
plt.show()


sns.boxplot(data_numeric['UNIT1 INV2 Power'])
plt.show()



sns.boxplot(data_numeric['UNIT2 INV1 Power'])
plt.show()



sns.boxplot(data_numeric['UNIT2 INV2 Power'])
plt.show()

sns.distplot(data_numeric['UNIT1 INV2 Power'])
plt.show()

num = data_numeric.corr()

sns.heatmap(num)

plt.scatter(data['UNIT1 INV1 Power'], data['DATE/TIME'])
plt.xlabel("Inventor1")
plt.ylabel("Date&Time")
plt.title("Grapgh between Inventor1 & Date/Time")
plt.show()

data_numeric.isnull().sum()

data_numeric = data_numeric.dropna()
data_numeric.isnull().sum()


'''WMS REPORT'''
data1 = pd.read_excel(r"D:\Solar Power\Dataset_253\WMS Report.xlsx")

data1.dtypes
data1_numeric = data1.select_dtypes(exclude=['object'])

data1_numeric



data1_numeric['DATE & TIME'] = data1_numeric['DATE & TIME'].astype("int64")

print("variance of the dataset")
data1_numeric.var()

print("mean of the data")
data1_numeric.mean()

print("Median of the data")
data1_numeric.median()

print("Mode of the object")
data1_numeric.mode()

print("standard deviation of the data")
data1_numeric.std()

print("Skewness of the data")
data1_numeric.skew()

print("kurtosis of the data")
data1_numeric.kurtosis()

plt.hist(data1_numeric['GII '])

plt.hist(data1_numeric['MODULE TEMP.1'])

plt.hist(data1_numeric['RAIN'])

plt.hist(data1_numeric['AMBIENT TEMPRETURE'])

sns.distplot(data1_numeric['GII '])

sns.distplot(data1_numeric['MODULE TEMP.1'])


cor = data1_numeric.corr()
sns.heatmap(cor)

data1_numeric.drop(['DATE 7 TIME'], axis = 1)

sns.boxplot(data1_numeric['GII '])
sns.boxplot(data1_numeric['MODULE TEMP.1'])

sns.boxplot(data1_numeric['RAIN'])
sns.boxplot(data1_numeric['AMBIENT TEMPRETURE'])

data1_numeric.isnull().sum()

from feature_engine.outliers import Winsorizer
winsor = Winsorizer(capping_method='iqr',
                    tail='both',
                    fold = 0.5,
                    variables = ['MODULE TEMP.1'])
data1_numeric = winsor.fit_transform(data1_numeric)
sns.boxplot(data1_numeric['MODULE TEMP.1'])

winsor = Winsorizer(capping_method='gaussian',
                    tail='both',
                    fold= 3,
                    variables=['RAIN'])
data1_numeric = winsor.fit_transform(data1_numeric) 
sns.boxplot(data1_numeric['RAIN'])

winsor = Winsorizer(capping_method='iqr',tail='both'
                    ,fold=0.5,variables=['AMBIENT TEMPRETURE'])
data1_numeric = winsor.fit_transform(data1_numeric)
sns.boxplot(data1_numeric['AMBIENT TEMPRETURE'])

