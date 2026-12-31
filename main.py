import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
cases = pd.read_csv("daily-new-confirmed-covid-19-cases-per-million-people.csv")
deaths = pd.read_csv("daily-new-confirmed-covid-19-deaths-per-million-people.csv")
vaccine= pd.read_csv("daily-covid-19-vaccine-doses-administered.csv")
# first 5
print(cases.head())
print(deaths.head())
print(vaccine.head())
#last 5
print(cases.tail())
print(deaths.tail())
print(vaccine.tail())
#total number of row and column
print(cases.shape)
print(deaths.shape)
print(vaccine.shape)

#columns name
print(cases.columns)
print(deaths.columns)
print(vaccine.columns)

#check data type
print(cases.dtypes)
print(deaths.dtypes)
print(vaccine.dtypes)
#check missing value
print(cases.isnull().sum())
print(deaths.isnull().sum())
print(vaccine.isnull().sum())
#check duplicate records
print(cases.duplicated().sum())
print(deaths.duplicated().sum())
print(vaccine.duplicated().sum())
#columns into datetime formate
cases['Day'] = pd.to_datetime(cases['Day'])
deaths['Day'] = pd.to_datetime(deaths['Day'])
vaccine['Day'] = pd.to_datetime(vaccine['Day'])
#check negative or invalid values
print("negative cases:",(cases['New cases (per 1M)']  < 0).sum())
cases = cases.sort_values('Day')
cases['Month'] = cases['Day'].dt.month
cases['year'] = cases['Day'].dt.year
#numpy operation
Afghanistan = cases[cases['Entity'] == 'Afghanistan']
#calculate maximum cases
print(np.max(Afghanistan['New cases (per 1M)']))
#calculate minimum cases
print(np.min(Afghanistan['New cases (per 1M)']))
# calculate total cases
print(np.sum(Afghanistan['New cases (per 1M)']))
# calculate standard deviation of cases
print(np.std(Afghanistan['New cases (per 1M)']))
# calculate average daily cases
Afghanistan = deaths[deaths['Entity'] == 'Afghanistan']
print(np.mean(Afghanistan['New deaths (per 1M)']))

#pandas operation
Afghanistan = vaccine[vaccine['Entity'] == 'Afghanistan']
#total confirmed cases
print(cases['New cases (per 1M)'].sum())
#total deaths
print(deaths['New deaths (per 1M)'].sum())
#total recovered cases
print(vaccine['COVID-19 doses (daily, 7-day average)'].sum())
result = cases.nlargest(100,['New cases (per 1M)'])
print(result)
#highest deaths
result1 = deaths.nlargest(100,['New deaths (per 1M)'])
print(result1)
#highest recoveries
result2 = vaccine.nlargest(100,['COVID-19 doses (daily, 7-day average)'])
print(result2)
#overall deaths rate
print('Death Rate %', deaths['New deaths (per 1M)'].sum() / cases['New cases (per 1M)'].sum() * 100)
#country wise analysis
top_cases = cases.groupby('Entity')['New cases (per 1M)'].max()
desh = ["India","United States","Brazil",'United Kingdom',"China"]
print(top_cases[desh])

print(top_cases.sort_values(ascending=False).head(10))

top_deaths = deaths.groupby('Entity')['New deaths (per 1M)'].max()
print(top_deaths.sort_values(ascending=False).head(10))

top_vaccine = vaccine.groupby('Entity')['COVID-19 doses (daily, 7-day average)'].max()
print(top_vaccine.sort_values(ascending=False).head(10))
print(top_deaths.min())

#Time based Analysis
deaths['Day'] = pd.to_datetime(deaths['Day'])
deaths['MonthYear'] = deaths['Day'].dt.to_period('M')
Monthly_deaths = deaths.groupby('MonthYear')['New deaths (per 1M)'].sum()
print(Monthly_deaths)

cases['Day'] = pd.to_datetime(cases['Day'])
cases['MonthYear'] = cases['Day'].dt.to_period('M')
Monthly_cases = cases.groupby('MonthYear')['New cases (per 1M)'].sum()
print(Monthly_cases) 

print(Monthly_cases.idxmax(),Monthly_cases.max())


#matplotlib
# line plot 
india = cases[cases['Entity'] == 'India']
plt.plot(india['Day'], india['New cases (per 1M)'],color='blue')
plt.title("1 .Daily COVID-19 cases - India")
plt.xlabel("Date")
plt.ylabel("cases") 
plt.show()
#Bar chart
top10 = top_cases.sort_values(ascending=False).head(10)
plt.bar(top10.index, top10.values,color='red')
plt.title("2.Top 10 coumtries by cases")
plt.xlabel("coumtry")
plt.ylabel("cases")
plt.xticks(rotation=45)
plt.show()

#pie chart 
plt.pie([cases['New cases (per 1M)'].sum(),
         deaths['New deaths (per 1M)'].sum(),
        vaccine['COVID-19 doses (daily, 7-day average)'].sum()],
         labels=['cases','Deaths','vaccine Doses'],
         autopct='%1.1f%%')
plt.title("3 cases vs Deaths vs vaccine")
plt.show()
#histogram
plt.hist(india['New cases (per 1M)'], bins=20, color='orange')
plt.title("4. Distribution of Daily Cases")
plt.xlabel("Cases")
plt.ylabel("Number of Days")
plt.show()

#scatter plot
plt.scatter(top_cases, top_deaths, color='purple')
plt.title("5. Cases vs Deaths")
plt.xlabel("Cases")
plt.ylabel("Deaths")
plt.show()
#horizontal bar chart
desh = ['India', 'United States', 'Brazil', 'United Kingdom', 'China']
plt.barh(desh, top_cases[desh].values, color='brown')
plt.title("6. Country-wise Comparison")
plt.xlabel("Cases")
plt.show()
#Area chart
Monthly_cases.plot(kind='area', color='green')
plt.title("7. Monthly Case Trends")
plt.xlabel("Month")
plt.ylabel("Cases")
plt.show()