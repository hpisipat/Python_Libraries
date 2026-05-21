import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Reading data from csv
df = pd.read_csv("C:/Users/Haritha Pisipati/Desktop/IITM/Retail_Transactions_Dataset.csv")
# first 5 rows
print()
print("Print first 5 rows --> ")
print()
print(df.head())

#last 5 rows
print()
print("Print last 5 rows --> ")
print()
print(df.tail())

#print(columns)
print()
print("Print Columns in the Data --> ")
print()
print(df.columns)

#print shape
print()
print("Print Shape of the Data --> ")
print()
print(df.shape)


#datatypes + null info
print()
print("Print Data Types --> ")
print()
print(df.info())

###############################################################

#Verifying the datatype of Date
print()
print("Verify DAtatype of Date column --> ")
print()
print(df['Date'].dtype)

#Convert Date column into datetime datatype
print()
print("Convert Date column into datetime datatype --> ")
print()
df['Date'] = pd.to_datetime(df['Date'], errors = 'coerce')
print()
print("Verify after datatype conversion -->")
print(df['Date'].dtype)
print()
print("Verify if any missing values in Date column")
print(df['Date'].isna().sum())

###############################################################

# Extract additional useful information

# Fetch Year
print()
print("Extract additional useful information - Year , Month , Month_Name , Day of Week, IsWeekend")
print()
df['Year'] = df['Date'].dt.year
print(df['Year'].min())
print(df['Year'].max())
print()
# Fetch Month
df['Month'] = df['Date'].dt.month
print(df['Month'])
print()

#Fetch Month Name
df['Month_Name'] = df['Date'].dt.month_name()
print(df['Month_Name'])
print()

#Fetch day_of_week
df['Day_Of_Week'] = df['Date'].dt.day_name()
print(df['Day_Of_Week'])
print()

# Transaction Date is weekend or not
df['IsWeekend'] = df['Date'].dt.weekday >= 5
print()
print(df[['Date','Year','Month','Month_Name','Day_Of_Week','IsWeekend']])

###############################################################

# Verify data in all columns for pre processing and cleanup

for col in df.columns:
    nulls = df[col].isna().sum()
    if nulls > 0:
        print(f"{col}: {nulls} missing values handled")
    print(col,df[col].dtype)
    # Date columns
    if(np.issubdtype(df[col].dtype,np.datetime64)):
        #df['Date'] = pd.to_datetime( df['Transaction_Date'], errors='coerce')
        # Remove invalid
        df.dropna(subset=['Date'], inplace=True)
        #df.dropna(  subset=[col], inplace = True)
    elif np.issubdtype(df[col].dtype, np.number):
        df[col] = df[col].fillna(df[col].median())

    # Categorical / object columns
    else:
        df[col] = df[col].fillna('Unknown')
    #print(df[col] , ' - ' ,df.isna().sum())
print()

###############################################################

#Verify if any missing values present in all columns

print("Verify Data")
print(df.columns, '-', df.isna().sum())

###############################################################

# Fetch total transactions
print()
print("#######################################################")
print()

print("Fetching Total number of transactions - "  )
print(df['Transaction_ID'].shape[0])

print()
print("#######################################################")
print()
print("Count of unique customers in the dataset - ")
print(df['Customer_Name'].nunique())

print()
print("#######################################################")
print()
print("Top 10 most common products sold across all transactions? - ")
print(df['Product'].value_counts().head(10))

print()
print("#######################################################")
print()
print("Cities having highest number of transactions - ")
print()
# printing normal txn counts group by city
print("Fetching the transaction count group by Cities")
print(df.groupby('City').size())
print()

print("Fetching the transaction count group by Cities")
print()
print("Fetching cities using value counts which is not helplful for plotting")
print(df['City'].value_counts())
print()
print("Printing the sorted data")
city_txn_count = df.groupby('City').size().reset_index(name='Transaction_Count')

city_txn_sorted_count = city_txn_count.sort_values(
                        by='Transaction_Count',
                        ascending =False
                         )
print(city_txn_sorted_count)

## Testing plotting of Series fetched using value_counts()
df['City'].value_counts().plot(kind='bar')
plt.show()

## Testing plotting of Data Frame
#city_txn_count.plot(kind ='bar')
city_txn_count.plot(
    x='City',
    y='Transaction_Count',
    kind='bar'
)
plt.xticks(rotation=45, ha='right')
plt.xlabel('City')

plt.ylabel('Transaction_Count')
plt.title('Cities with Max transactions')
plt.show()

##########################################################

# Task 3

print()
print("###################################################")
print()

# Which customer categories spend the most on average
print("Which customer categories spend the most on average -->")
print()
print(df.groupby('Customer_Category')['Total_Cost'].agg('mean'))

# Do certain customer categories prefer specific payment methods?
print()
print("Do certain customer categories prefer specific payment methods? ")
print()

payment_pref = pd.crosstab(
        df['Customer_Category'],
        df['Payment_Method']
)
print(payment_pref)
print()
# Converting the data into percentage
print("Data in percentage --> ")
payment_pref_pct = payment_pref.div(payment_pref.sum(axis=1), axis=0) * 100
print(payment_pref_pct)

print()
print("Plotting the Data")
payment_pref_pct.plot(kind='bar', stacked=True)
plt.title('Payment Method Preference by Customer Category')
plt.ylabel('Percentage of Transactions')
plt.xlabel('Customer Category')
plt.legend(title='Payment Method')
plt.tight_layout()
plt.savefig('Payment_Preference_Customer_Category.png')
plt.show()

print()
#average number of items bought per transaction per store type
print("Average number of items bought per transaction per store type -->")
print()
print(df.groupby('Store_Type')['Total_Items'].mean())
####################################################################

# Task 4
print()
print("##################################################")
print()

# Average cost of transactions where a discount was applied vs not applied?

print("Average cost of transactions where a discount was applied vs not applied?")

print(df.groupby('Discount_Applied')['Total_Cost'].mean())
print()

# Compare the average number of items purchased for different promotion types.
print("Compare the average number of items purchased for different promotion types")
print(df.groupby('Promotion')['Total_Items'].mean())

# Which promotion type seems to be most effective in terms of increasing total cost?
print()
print("Which promotion type seems to be most effective in terms of increasing total cost?")
avg_cost_promo = (
    df[df['Promotion'] != 'Unknown'].groupby('Promotion')['Total_Cost']
      .mean()
      .sort_values(ascending=False)
)

print("Average Cost - ")
print(avg_cost_promo)

most_effective = avg_cost_promo.idxmax()
highest_avg_cost = avg_cost_promo.max()

print("Most effective promotion type:", most_effective)
print("Highest average transaction cost:", highest_avg_cost)


####################################################################

# Task 5 - Seasonality Trends
print()
print("##################################################")
print()

# Which season has the highest total revenue
print("Which season has the highest total revenue --> ")
print(df.groupby('Season')['Total_Cost'].agg('sum'))

# Are there seasonal preferences for certain store types or product categories?
print("Are there seasonal preferences for certain store types or product categories? ")
print()
print("Sesaonal preference by store types -->")
season_store = df.groupby(['Season', 'Store_Type'])['Total_Cost'].sum().reset_index()
print(season_store)
print()
print("Plotting the data - ")
#plt.figure(figsize=(12,6))
pivot_df = season_store.pivot(index='Season', columns='Store_Type', values='Total_Cost')
pivot_df.plot(kind='bar', figsize=(12,6))
plt.title('Seasonal Preference by Store Type')
plt.xlabel('Season')
plt.ylabel('Total Cost')
plt.legend(title='Store Type')
plt.tight_layout()
plt.savefig("Seasonal_Pref_StoreType.png")
plt.show()
print("###############################################################")
print()

#print("Seasonal preference by product category --> ")
#season_category = df.groupby(['Season', 'Product'])['Total_Cost'].sum().reset_index()
#print()
#print("Plotting the data")
#p_df = season_category.pivot(index='Season', columns='Product', values='Total_Cost')
#print("")
#print("Printing the piviot table to see data")
#print()
#print(p_df)
#p_df.plot(kind='bar', figsize=(14,6))
#plt.title('Seasonal Preference by Product Category')
#plt.xlabel('Season')
#plt.ylabel('Total Cost')
#plt.legend(title='Product Category')
#plt.tight_layout()
#plt.savefig("Seasonal_Pref_ProductCategory.png")
#plt.show()

#Create a plot showing average spending per season.
print()
print("Create a plot showing average spending per season")
print()

avg_spending_season = df.groupby('Season')['Total_Cost'].mean()
avg_spending_season.plot(kind='bar')
plt.title('Average Spending per Season')
plt.xlabel('Season')
plt.ylabel('Average Total Cost')
plt.savefig("Avg_Spend_per_Season")
plt.show()


####################################################################

# Task 6
print()
print("##################################################")
print()
# Visualisation Dashboard
print("Bar plot of the number of transactions per city")
txn_per_city = df.groupby('City')['Transaction_ID'].count()
txn_per_city.plot(kind='bar')
plt.ylabel('Transaction count')
plt.title('Transaction count per city')
plt.savefig('BarPlot_Txn_per_city.png')
plt.show()

print()
#Pie chart showing distribution of payment methods
print("Pie chart showing distribution of payment methods")
payment_counts = df['Payment_Method'].value_counts()
print(payment_counts)

plt.figure(figsize=(6,6))
payment_counts.plot(
    kind='pie',
    autopct='%1.1f%%',
    startangle=90
)

plt.title('Distribution of Payment Methods')
plt.ylabel('')   # removes default y-label
plt.tight_layout()
plt.savefig('Payment_Method_Distribution.png')
plt.show()

print()
#Line chart of monthly revenue trends (grouped by year if applicable)
print("Line chart of monthly revenue trends (grouped by year if applicable)")

monthly_revenue = (
    df.groupby(['Year', 'Month'])['Total_Cost']
      .sum()
      .reset_index()
)

pivot_df = monthly_revenue.pivot(
    index='Month',
    columns='Year',
    values='Total_Cost'
)
plt.figure(figsize=(12,6))
pivot_df.plot(marker='o')
plt.title('Monthly Revenue Trends by Year')
plt.xlabel('Month')
plt.ylabel('Total Revenue')
plt.xticks(range(1,13))
plt.grid(True)
plt.tight_layout()
plt.savefig('Monthly_Revenue_Trends.png')
plt.show()

print()
#Heatmap or stacked bar showing revenue by season and customer category
print("Heatmap or stacked bar showing revenue by season and customer category")

season_customer = (
    df.groupby(['Season', 'Customer_Category'])['Total_Cost']
      .sum()
      .reset_index()
)

print(season_customer.head())

pivot_df = season_customer.pivot(
    index='Season',
    columns='Customer_Category',
    values='Total_Cost'
)

pivot_df.plot(
    kind='bar',
    stacked=True,
    figsize=(12,6)
)

plt.title('Stacked Bar - Revenue by Season and Customer Category')
plt.xlabel('Season')
plt.ylabel('Total Revenue')
plt.legend(title='Customer Category')
plt.tight_layout()
plt.savefig('Revenue_Season_CustomerCategory.png')
plt.show()

