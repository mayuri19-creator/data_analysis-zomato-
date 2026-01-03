import pandas as pd 

df = pd.read_csv("ZomatoData.csv")
print(df)
#inspect head, tail, datatypes 
print(df.head())
print(df.tail())
print(df.dtypes)

#mean meadian and mode of the data
numeric_cols = df.select_dtypes(include='number').columns  # selects all numeric columns

summary_stats = pd.DataFrame({
    'mean': df[numeric_cols].mean(),
    'median': df[numeric_cols].median(),
    'mode': df[numeric_cols].mode().iloc[0]  # first mode for each column
})

print(summary_stats)

#convert the data tyope of column rate 
def handlerate(value):
    try:
        # check if value is a string
        if isinstance(value, str):
            # split by '/' and take the first part
            return float(value.split('/')[0])
        else:
            return None
    except:
        return None

df['rate']=df['rate'].apply(handlerate)
print(df.head())

#change the column names 
# rename columns
df.rename(columns={
    "approx_cost(for two people)": "cost",
    "listed_in(type)": "type"
}, inplace=True)
print(df.head())


#affordable high rated restaurants 
affordable = df[(df['cost']<400 &(df['rate']>4.0))]
affordable.to_csv('affordble_high_rated_restaurants.csv',index=False)

#average rate by type 
avg_rating_by_type = df.groupby("type")["rate"].mean().reset_index()
avg_rating_by_type.to_csv("average_rating_by_type.csv", index=False)

print("Average rating by restaurant type saved to average_rating_by_type.csv")

#save online order vs rating 
online_vs_rating=df.groupby('online_order')['rate'].mean().reset_index()
online_vs_rating.to_csv('online_order_vs_rateing.csv',index=False)

#which type of restaurants recieved the more offline orders so that zomato can provide customers with some good offers
# Filter only offline orders
offline_orders = df[df['online_order'] == 'No']

# Count offline orders by restaurant type
offline_counts = offline_orders['type'].value_counts()

#Get the type with the maximum offline orders
most_offline_type = offline_counts.idxmax()
max_offline_orders = offline_counts.max()

print("Restaurant type with most offline orders:")
print("Type:", most_offline_type)
print("Number of offline orders:", max_offline_orders)

offline_counts.to_csv("offline_orders_by_type.csv", index=False)

#replace 0 vots restaurants by median
# Calculate the median of 'votes' ignoring zeros
median_votes = df[df['votes'] != 0]['votes'].median()

# Replace 0 votes with the median
df['votes'] = df['votes'].replace(0, median_votes)
print("0 votes replaced with median:", median_votes)

#how many restaurant get book_table
# Count restaurants that allow booking
book_table_count = df[df['book_table'] == 'Yes'].shape[0]

print("Number of restaurants that provide book_table option:", book_table_count)





