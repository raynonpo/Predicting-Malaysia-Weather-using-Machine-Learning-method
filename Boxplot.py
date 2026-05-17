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


# for col in df.columns:
#     if col not in ['datetime', 'year', 'month', 'day', 'month_day'] and pd.api.types.is_numeric_dtype(df[col]):
#         target_column = col
#
#         for year, color in color_map.items():
#             print(f"Plotting {year}, {col}")
#             df_year = df[df['year'] == year]
#
#             # Skip if column is not in df_year or all NaNs
#             if df_year.empty or df_year[target_column].dropna().empty:
#                 print(f"Skipping {year} - no data in {target_column}")
#                 continue
#
#             plt.figure(figsize=(12, 5))
#             plt.plot(df_year['month_day'], df_year[target_column], label=str(year), color=color, alpha=0.5)
#             plt.title(f"{year} - {target_column}")
#             plt.xlabel("Month-Day")
#             plt.ylabel(target_column)
#             plt.grid(True)
#             unique_days = df['month_day'].sort_values().unique()
#             tick_indices = list(range(0, len(unique_days), 7))
#             tick_labels = unique_days[tick_indices]
#             plt.tight_layout()
#             plt.legend()
#
#             filename = f"{year}_{col}_XDatetime.jpeg"
#             plt.savefig(filename, format='jpeg', dpi=300)
#             plt.close()  # <-- Prevents blank plots and memory issues
def get_boxplot_whiskers(data):
    q1 = data.quantile(0.25)
    q3 = data.quantile(0.75)
    iqr = q3 - q1
    lower_whisker = data[data >= (q1 - 1.5 * iqr)].min()
    upper_whisker = data[data <= (q3 + 1.5 * iqr)].max()
    return lower_whisker, upper_whisker
# Set plot style

for col in df.columns:
    if col not in ['datetime', 'year', 'month', 'day', 'month_day'] and pd.api.types.is_numeric_dtype(df[col]):
        target_column = col
        sns.set(style="whitegrid")

        # Create subplots
        plt.figure(figsize=(14, 6))

        # Overall box plot
        plt.subplot(1, 2, 1)
        sns.boxplot(y=df[target_column])
        plt.title(f'Overall {target_column} Distribution')
        lower, upper = get_boxplot_whiskers(df[target_column])
        plt.text(0, lower, f'Min: {lower:.2f}', ha='center', va='bottom', color='blue')
        plt.text(0, upper, f'Max: {upper:.2f}', ha='center', va='top', color='red')

        # Box plot by year
        plt.subplot(1, 2, 2)
        sns.boxplot(x='year', y=target_column, data=df)
        plt.title(f'{target_column} Distribution by Year')
        plt.xticks(rotation=45)

        for i, year in enumerate(sorted(df['year'].unique())):
            year_data = df[df['year'] == year][target_column]
            lower, upper = get_boxplot_whiskers(year_data)
            plt.text(i, lower, f'{lower:.1f}', ha='center', va='bottom', fontsize=8, color='blue')
            plt.text(i, upper, f'{upper:.1f}', ha='center', va='top', fontsize=8, color='red')

        plt.tight_layout()
        filename = f"Boxplot for {target_column}.jpeg"
        plt.savefig(filename, format='jpeg', dpi=300)
        plt.close()