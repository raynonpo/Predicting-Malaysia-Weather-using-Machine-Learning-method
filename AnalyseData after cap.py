import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
from scipy.stats import linregress

from scipy.stats import linregress
file='cap.csv'
df = pd.read_csv(file)
df = df.drop(['Unnamed: 0',"severerisk","preciptype"], axis=1)

unique_conditions = df['conditions'].unique()
print(unique_conditions)

weather_map2 = {
    'Partially cloudy': 3,
    'Overcast': 1,
    'Rain, Partially cloudy': 4,
    'Rain, Overcast': 5,
    'Clear': 2,
}
df["conditions"]=df['conditions'].replace(weather_map2)
# df['icon'] = df['icon'].replace(weather_map)
df['datetime'] = pd.to_datetime(df['datetime'])
df.set_index('datetime', drop=False, inplace=True)

df.sort_index(inplace=True)

# Interpolate the specific column over time
df['uvindex'] = df['uvindex'].interpolate(method='time')
df['sealevelpressure'] = df['sealevelpressure'].interpolate(method='time')
df['visibility'] = df['visibility'].interpolate(method='time')
df['solarradiation'] = df['solarradiation'].interpolate(method='time')
df['solarenergy'] = df['solarenergy'].interpolate(method='time')
summary = pd.DataFrame({
    'Data Type': df.dtypes,
    'Missing Values': df.isnull().sum(),
    'Unique Values': df.nunique()
})
print(summary)
pd.set_option('display.max_columns', None)  # Show all columns
print("\nStatistical Summary:")
print(df.describe())


# #===================Adjustment 2024
# start_date = pd.Timestamp('2024-12-27')
# end_date = pd.Timestamp('2024-12-31')
# # Apply condition
# mask = (df.index >= start_date)
# df.loc[mask, 'humidity'] = (((df.loc[mask , 'humidity'] - 29) / 6.5) * 12.4) + 79
# start_date = pd.Timestamp('2024-12-01')
# end_date = pd.Timestamp('2024-12-26')
# # Apply condition
# mask = (df.index >= start_date) & (df.index <= end_date)
# df.loc[mask, 'humidity'] = (((df.loc[mask , 'humidity'] - 54) / 28) * 12.4) + 79


# #===================Adjustment 2023
# start_date = pd.Timestamp('2023-01-01')
# end_date = pd.Timestamp('2023-02-08')
# # Apply condition
#
# mask = (df.index >= start_date) & (df.index <= end_date)
# df.loc[mask, 'humidity'] = (((df.loc[mask , 'humidity'] - 27) / 9) * 12.4) + 80
# start_date = pd.Timestamp('2023-02-08')
# end_date = pd.Timestamp('2023-02-09')
# # Apply condition
#
# mask = (df.index >= start_date) & (df.index <= end_date)&(df['humidity'] < 40)
# df.loc[mask, 'humidity'] = (((df.loc[mask , 'humidity'] - 27) / 9) * 12.4) + 80
# start_date = pd.Timestamp('2023-03-21')
# end_date = pd.Timestamp('2023-04-13')
# # Apply condition
# mask = (df.index >= start_date) & (df.index <= end_date)&(df['humidity'] < 40)
# df.loc[mask, 'humidity'] = (((df.loc[mask , 'humidity'] - 27) / 9) * 12.4) + 80
# start_date = pd.Timestamp('2023-07-01')
# end_date = pd.Timestamp('2023-09-25')
# # Apply condition
# mask = (df.index >= start_date) & (df.index <= end_date)&(df['humidity'] < 40)
# df.loc[mask, 'humidity'] = (((df.loc[mask , 'humidity'] - 27) / 9) * 12.4) + 80
# #===================Adjustment 2022

# Apply condition
# start_date = pd.Timestamp('2022-01-15')
# end_date = pd.Timestamp('2022-10-29')
# mask = ((df.index.year == 2022)&(df['humidity'] < 40))&(df.index >= start_date) & (df.index <= end_date)
# df.loc[mask, 'humidity'] = (((df.loc[mask , 'humidity'] - 27) / 9) * 12.4) + 80
# mask = ((df.index.year == 2022)&(df['humidity'] < 40))&(df.index.month.isin([12]))
# df.loc[mask, 'humidity'] = (((df.loc[mask , 'humidity'] - 27) / 9) * 12.4) + 80
# # #===================Adjustment 2021
# mask = (df.index.year == 2021) & (df.index.month.isin([9, 11,12]))
# df.loc[mask & (df['humidity'] < 40), 'humidity'] = (((df.loc[mask , 'humidity'] - 27) / 9) * 12.4) + 80
# start_date = pd.Timestamp('2021-10-01')
# end_date = pd.Timestamp('2021-10-15')
# mask = (df.index >= start_date) & (df.index <= end_date) & (df['humidity'] < 40)
# df.loc[mask , 'humidity'] = (((df.loc[mask , 'humidity'] - 27) / 9) * 12.4) + 80
# # #===================Adjustment 2019
# start_date = pd.Timestamp('2019-03-17')
# end_date = pd.Timestamp('2019-06-09')
# # Apply condition
# mask = (df.index >= start_date) & (df.index <= end_date) & (df['humidity'] < 40)
# df.loc[mask , 'humidity'] = (((df.loc[mask , 'humidity'] - 27) / 9) * 12.4) + 80
#
# # #===================Adjustment 2018
# mask_dec = (df.index.year == 2018) & (df.index.month.isin([2,3]))
# df.loc[mask_dec & (df['humidity'] < 40), 'humidity'] = (((df.loc[mask_dec & (df['humidity'] < 40), 'humidity'] - 27) / 9) * 12.4) + 80
# #===================Adjustment 2017
# mask_dec = (df.index.year == 2017) & (df.index.month.isin([7,8,11,12]))
# df.loc[mask_dec & (df['humidity'] < 40), 'humidity'] = (((df.loc[mask_dec & (df['humidity'] < 40), 'humidity'] - 27) / 9) * 12.4) + 80
# # #===================Adjustment 2016
# mask_dec = (df.index.year == 2016)
# mask_humidity = df['humidity'] < 40
# mask = mask_dec & mask_humidity
# df.loc[mask, 'humidity'] = (((df.loc[mask, 'humidity'] - 27) / 9) * 12.4) + 80


def save_correlation_matrix(data, title, filename):
    corr = data.corr(numeric_only=True)
    plt.figure(figsize=(10, 8))
    sns.heatmap(corr, annot=True, cmap='coolwarm', fmt='.2f', square=True)
    plt.title(title)
    plt.tight_layout()
    plt.savefig(f"CorrelationMatrix\\{filename}", dpi=300)
    plt.close()

save_correlation_matrix(df, 'Correlation Matrix - Overall', 'correlation_matrix_overall.jpeg')

for year in sorted(df.index.year.unique()):
    df_year = df[df.index.year == year]
    save_correlation_matrix(df_year, f'Correlation Matrix - {year}', f'correlation_matrix_{year}.jpeg')






# print("Min",df['humidity'].min())
# print("Max",df['humidity'].max())
# correlation_matrix = df.corr(numeric_only=True)
# plt.figure(figsize=(10, 8))
# sns.heatmap(df.corr(numeric_only=True), annot=True, cmap='coolwarm', fmt=".2f")
# plt.title('Correlation Matrix')
# plt.show()
# plt.savefig('correlation_matrix.jpeg', format='jpeg', dpi=300)
# plt.close()


# numeric_df = df.select_dtypes(include='number')
#
# # Create pairplot
# sns.pairplot(numeric_df, kind='scatter', corner=True,height=2, aspect=1,markers=0.001)  # corner=True avoids duplicate plots
# plt.suptitle("Pairwise Correlation (Linear Relationships)", y=1.02)
# plt.tight_layout()
#
# # Show the plot
# plt.show()

# for col in df.columns:
#     if col != 'datetime' and pd.api.types.is_numeric_dtype(df[col]):
#         plt.figure(figsize=(10, 4))
#         plt.plot(df['datetime'], df[col], label=col)
#         plt.title(f"{col} over time")
#         plt.xlabel("Datetime")
#         plt.ylabel(col)
#         plt.grid(True)
#         plt.tight_layout()
#         plt.legend()
#         plt.savefig(f'{col}XDatetime.jpeg', format='jpeg', dpi=300)
color_map = {
    2013: 'red',
    2014: 'blue',
    2015: 'yellow',
    2016: 'green',
    2017: 'orange',
    2018: 'cyan',
    2019: 'purple',
    2020:'cyan',
    2021:'red',
    2022:'blue',
    2023:  'yellow',
    2024:'green'
}
# for col in df.columns:
#     if col != 'datetime' and pd.api.types.is_numeric_dtype(df[col]):
#         plt.figure(figsize=(10, 4))
#         target_column=col
#         target_year=2024
#         plt.plot(df['datetime'], df[target_column], label=target_column, color='blue')
#         plt.title(f"{target_column} ")
#         plt.xlabel("Date")
#         plt.ylabel(target_column)
#         plt.grid(True)
#         plt.tight_layout()
#         plt.legend()
#         plt.savefig(f'{col}XDatetime.jpeg', format='jpeg', dpi=300)
# for col in df.columns:
#     if col not in ['datetime', 'year', 'month','day'] and pd.api.types.is_numeric_dtype(df[col]):
#         #plt.figure(figsize=(10, 4))
#         target_column=col
#         count=-1
#         plt.figure(figsize=(12, 5))
#         for year, color in color_map.items():
#             count += 1
#             if count<7: continue
#             # if count>14:break
#             print(year)
#             df_year = df[df['year'] == year]
#             if not df_year.empty:
#                 plt.plot(df_year['month_day'], df_year[target_column], label=str(year), color=color,alpha=0.5)
#             count+=1
#         plt.title(f"{target_column} ")
#         plt.xlabel("Date")
#         unique_days = df['month_day'].unique()
#         tick_indices = list(range(0, len(unique_days), 7))
#         tick_labels = unique_days[tick_indices]
#
#         plt.xticks(tick_indices, tick_labels, rotation=45)
#         plt.ylabel(target_column)
#         plt.tight_layout()
#         plt.autoscale(enable=True, axis='both', tight=True)
#
#         plt.legend()
#         plt.savefig(f'{col}XDatetime.jpeg', format='jpeg', dpi=300)


# print(df[df['year'] == 2014]['cloudcover'])

#=========================Unique Value
# for col in df.columns:
#     unique_vals = df[col].unique()
#     if len(unique_vals) < 15:
#         print(f"Column: {col}")
#         print(f"Unique values ({len(unique_vals)}): {unique_vals}")
#         print("-" * 40)
#

#============================print 2 consecutive year
# df_year = df.copy()
#
# # Prepare parsed month-day column (assuming month_day like '01-01')
# df_year['parsed_date'] = pd.to_datetime(df_year['month_day'], format='%m-%d', errors='coerce')
#
# # Drop rows with invalid dates (e.g., Feb 29 on non-leap years)
# df_year = df_year.dropna(subset=['parsed_date'])
#
# # # Sort by parsed date
# df_year = df_year.sort_values(by='parsed_date')
#
# for col in df.columns:
#     if col not in ['datetime', 'year', 'month', 'day', 'month_day'] and pd.api.types.is_numeric_dtype(df[col]):
#         target_column = col
#         # Get sorted list of unique years
#         years = sorted(df_year['year'].unique())
#
#         # Loop through consecutive year pairs
#         for i in range(len(years) - 1):
#             year1 = years[i]
#             year2 = years[i + 1]
#
#             plt.figure(figsize=(12, 5))
#
#             for year in [year1, year2]:
#                 df_y = df_year[df_year['year'] == year]
#                 color = color_map[year]
#                 if not df_y.empty:
#                     plt.plot(df_y['parsed_date'], df_y[target_column],
#                              label=str(year), color=color, alpha=0.6)
#
#             # Customize plot
#             plt.title(f"{target_column}: {year1} vs {year2}")
#             plt.xlabel("Date")
#             plt.ylabel(target_column)
#
#             # Format X-axis ticks: every 7 days
#             tick_indices = list(range(0, len(df_year['parsed_date'].unique()), 7))
#             tick_labels = df_year['parsed_date'].dt.strftime('%m-%d').unique()[tick_indices]
#             plt.xticks(tick_indices, tick_labels, rotation=45)
#
#             plt.autoscale(enable=True, axis='both', tight=True)
#             plt.tight_layout()
#             plt.legend()
#
#             # Save figure
#             plt.savefig(f'AfterCap\\{target_column}_{year1}_vs_{year2}.jpeg', format='jpeg', dpi=300)
#             plt.close()


#====================linear regression
# df['Date'] = pd.to_datetime(df['datetime'])
# df['Year'] = df['datetime'].dt.year
# df['Month'] = df['datetime'].dt.month
# monthly_equations = []
# year_to_analyze = 2024
# df_year = df[df['Year'] == year_to_analyze]
# for month in range(1, 13):
#     df_month = df_year[df_year['Month'] == month].copy()
#
#     if df_month.empty:
#         continue
#
#     # Use ordinal dates or index as X
#     df_month = df_month.sort_values('Date')
#     X = df_month['Date'].map(pd.Timestamp.toordinal)  # or use range(len(df_month))
#     y = df_month['humidity']
#
#     # Linear regression
#     slope, intercept, r_value, p_value, std_err = linregress(X, y)
#     if month==11:
#         mean_11 = df_month.mean()
#         std_11 = df_month.std()
#     if month==12:
#         mean_12 = df_month.mean()
#         std_12 = df_month.std()
#         df_month['humidity'] = (df_month['humidity'] - mean_12) / std_12 * std_11 + mean_11
#
#     slope, intercept, r_value, p_value, std_err = linregress(X, y)
#     equation = f"humidity = {slope:.4f} * date_ordinal + {intercept:.2f}"
#
#     monthly_equations.append({
#         'Month': month,
#         'Equation': equation,
#         'R²': r_value**2,
#         'P-Value': p_value
#     })
#
# # Convert to DataFrame
# results_df = pd.DataFrame(monthly_equations)
#
# # Display
# print(results_df)


# humidity_11_2024 = df[(df.index.year == 2024) & (df.index.month == 11)]
# humidity_12_2024 = df[(df.index.year == 2024) & (df.index.month == 12)]
# mean_11 = humidity_11_2024["humidity"].mean()
# std_11 = humidity_11_2024["humidity"].std()
# mean_12 = humidity_12_2024["humidity"].mean()
# std_12 = humidity_12_2024["humidity"].std()
# humidity_12_2024["humidity"] = (humidity_12_2024["humidity"] - mean_12) / std_12 * std_11 + mean_11
#
# print(humidity_11_2024["humidity"])
# print(humidity_12_2024["humidity"])

#===============linear regression
# year_to_analyze = 2024
# df['Year'] = df['datetime'].dt.year
# df['Month'] = df['datetime'].dt.month
# df_year = df[df['Year'] == year_to_analyze]
#
# # Store results
# monthly_equations = []
# for month in range(1, 13):
#     df_month = df_year[df_year['Month'] == month].copy()
#     if df_month.empty:
#         continue
#
#     # Use ordinal dates or index as X
#     df_month = df_month = df_month.sort_index()
#     X = df_month['datetime'].map(pd.Timestamp.toordinal)  # or use range(len(df_month))
#     y = df_month['humidity']
#
#     # Linear regression
#     slope, intercept, r_value, p_value, std_err = linregress(X, y)
#
#     equation = f"humidity = {slope:.4f} * date_ordinal + {intercept:.2f}"
#     monthly_equations.append({
#         'Month': month,
#         'Equation': equation,
#         'R²': r_value**2,
#         'P-Value': p_value
#     })
#
# # Convert to DataFrame
# results_df = pd.DataFrame(monthly_equations)
#
# # Display
# print(results_df)
#===============get monthly mean
# Year=2024
# df['Date'] = pd.to_datetime(df['datetime'])
# df['year_month'] = df['Date'].dt.to_period('M')
# monthly_mean = df.groupby('year_month')['humidity'].mean()
# df_Cyear = df[df['Date'].dt.year == Year].copy()
# df_Cyear.set_index('Date', inplace=True)
# monthly_mean_Cyear = df_Cyear['humidity'].resample('M').mean()
# monthly_std_Cyear = df_Cyear['humidity'].resample('M').std()
# monthly_max_Cyear = df_Cyear['humidity'].resample('M').max()
# for i,j,k in zip(monthly_mean_Cyear,monthly_std_Cyear,monthly_max_Cyear):
#     print(i,j,k)
# start_day = '12-01'
# end_day = '12-26'
# start_date = pd.Timestamp(f'{Year}-{start_day}')
# end_date = pd.Timestamp(f'{Year}-{end_day}')
# # Create mask for the date range
# mask = (df.index >= start_date) & (df.index <= end_date)
# # Apply mask to the desired column (e.g., 'humidity')
# subset = df.loc[mask, 'humidity']
# avg = subset.mean()
# std = subset.std()
# max_val = subset.max()
# print("special")
# print(avg,std,max_val)
# Calculate statistics

#====================plot for month
# col_to_plot='humidity'
#
# df_year = df[df.index.year == Year]
#
# df_year['year_month'] = df_year.index.to_period('M')
# # print(df_year['humidity'])
# for period, group in df_year.groupby('year_month'):
#     group = group.sort_index()
#
#     plt.figure(figsize=(20, 8))
#     plt.plot(group.index, group[col_to_plot], marker='o')
#     plt.title(f'{col_to_plot} over time - {period}')
#     plt.xlabel('Time')
#     plt.ylabel(col_to_plot)
#     plt.grid(True)
#     plt.tight_layout()
#     plt.savefig(f'checking\\{col_to_plot}_{period}.jpeg', format='jpeg', dpi=300)
#     plt.close()

#=================================plot by day
# col_to_plot = 'humidity'
# Year = 2024
# df_dec = df[(df.index.year == Year) & (df.index.month == 12)]
#
# # Create a year-month-day period for daily grouping
# df_dec['year_month_day'] = df_dec.index.to_period('D')
#
# # Plot each day's data
# for period, group in df_dec.groupby('year_month_day'):
#     group = group.sort_index()
#
#     plt.figure(figsize=(16, 6))
#     plt.plot(group.index, group[col_to_plot], marker='o')
#     plt.title(f'{col_to_plot} over time - {period}')
#     plt.xlabel('Time')
#     plt.ylabel(col_to_plot)
#     plt.grid(True)
#     plt.tight_layout()
#     plt.savefig(f'checking/checking 2/{col_to_plot}_{period}.jpeg', format='jpeg', dpi=300)
#     plt.close()
dffinal=df[['temp','feelslike','humidity','precip','precipprob','cloudcover','visibility','conditions','icon']]
dffinal.to_csv("final.csv")