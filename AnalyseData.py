import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
file='out.csv'
df = pd.read_csv(file)
df = df.drop(['stations', 'name',"Unnamed: 0","snow","snowdepth"], axis=1)
df['datetime'] = pd.to_datetime(df['datetime'])

df['year'] = df['datetime'].dt.year
df['month_day'] = df['datetime'].dt.strftime('%m-%d')
# print("conditions", df['conditions'].unique())
print("icon",df['icon'].unique())
summary = pd.DataFrame({
    'Data Type': df.dtypes,
    'Missing Values': df.isnull().sum(),
    'Unique Values': df.nunique()
})
weather_map = {
    'clear-day': 1,
    'partly-cloudy-night': 2,
    'partly-cloudy-day': 2,
    'cloudy': 3,

    'rain': 6,
    'fog': 4,

    'wind': 5
}
df['icon'] = df['icon'].replace(weather_map)

print(summary)
pd.set_option('display.max_columns', None)  # Show all columns
print("\nStatistical Summary:")
print(df.describe())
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
#============================================================================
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
#============================================================================
# for col in df.columns:
#     if col not in ['datetime', 'year', 'month', 'day', 'month_day'] and pd.api.types.is_numeric_dtype(df[col]):
#         target_column = col
#         # Get sorted list of unique years
#         years = sorted(df['year'].unique())
#         # Loop through consecutive year pairs
#         for i in range(len(years) - 1):
#             year1 = years[i]
#             year2 = years[i + 1]
#             plt.figure(figsize=(12, 5))
#             for j, year in enumerate([year1, year2]):
#                 df_year = df[df['year'] == year]
#                 color=color_map[year]
#                 if not df_year.empty:
#                     plt.plot(df_year['month_day'], df_year[target_column],
#                              label=str(year), color=color, alpha=0.6)
#             # Customize plot
#             plt.title(f"{target_column}: {year1} vs {year2}")
#             plt.xlabel("Date")
#             unique_days = sorted(df['month_day'].unique())
#             tick_indices = list(range(0, len(unique_days), 7))
#             tick_labels = [unique_days[idx] for idx in tick_indices]
#             plt.xticks(tick_indices, tick_labels, rotation=45)
#             plt.ylabel(target_column)
#
#             plt.autoscale(enable=True, axis='both', tight=True)
#             plt.tight_layout()
#             plt.legend()
#             # Save figure
#             plt.savefig(f'{target_column}_{year1}_vs_{year2}.jpeg', format='jpeg', dpi=300)
#             plt.close()
#windgust,windspeed,winddir
