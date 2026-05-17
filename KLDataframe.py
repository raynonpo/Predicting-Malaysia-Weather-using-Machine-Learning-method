import pandas as pd
import glob
import os
import numpy as np
# Define the directory containing CSV files
directory = "Kuala Lumpur"
import matplotlib.pyplot as plt


# Get all CSV files in the directory
csv_files = glob.glob( "*.csv")

# Initialize a list to store DataFrames grouped by column size
dfs_by_column_size = {}
def round_up_to_sig(x, original_x):
    if original_x==0:
        sig_digits=1
    else:
        stringi = str(original_x)
        stringi=stringi.split(".")[1]
        sig_digits=len(stringi)
    rounded = round(x,sig_digits)  # Round **up** while preserving significant digits
    return rounded
def convertToMetric(df):
    mask = df['temp'] > 50
    df.loc[mask, 'temp'] = df.loc[mask, 'temp'].apply(lambda x: round_up_to_sig((x - 32) * 5 / 9, x))
    df.loc[mask, 'feelslike'] = df.loc[mask, 'feelslike'].apply(lambda x: round_up_to_sig((x - 32) * 5 / 9, x))
    df.loc[mask, 'dew'] = df.loc[mask, 'dew'].apply(lambda x: round_up_to_sig((x - 32) * 5 / 9, x))
    df.loc[mask, ['precip', 'snow', 'snowdepth']] = df.loc[mask, ['precip', 'snow', 'snowdepth']].applymap(
        lambda x: round_up_to_sig(x * 25.4, x)
    )  # Convert inches to mm
    df.loc[mask, ['windgust', 'windspeed', 'visibility']] = df.loc[
        mask, ['windgust', 'windspeed', 'visibility']].applymap(
        lambda x: round_up_to_sig(x * 1.60934, x)
    )  # Convert mph/miles to kph/km
    return df

# Read all CSV files and group by column count
for file in csv_files:
    df = pd.read_csv(file)
    col_count = df.shape[1]  # Number of columns
    if col_count not in dfs_by_column_size:
        dfs_by_column_size[col_count] = []
    dfs_by_column_size[col_count].append(df)

# Merge DataFrames with the same column size
merged_dfs = {col_count: pd.concat(dfs, ignore_index=True) for col_count, dfs in dfs_by_column_size.items()}

# If you want the DataFrame with the most common column size
most_common_col_size = max(merged_dfs, key=lambda k: len(dfs_by_column_size[k]))
final_df = merged_dfs[most_common_col_size]
final_df['datetime'] = pd.to_datetime(final_df['datetime'])
#===============fixing
final_df = final_df[~((final_df['datetime'].dt.year == 2024) & (final_df['datetime'].dt.month == 12))]
df_new = pd.read_csv('kuala Lumpur 2024-12-01 to 2024-12-31.csv', parse_dates=['datetime'])
final_df = pd.concat([final_df, df_new], ignore_index=True)
# final_df.drop_duplicates(subset='datetime', keep='first', inplace=True)
final_df.sort_values(by='datetime', inplace=True)




#==============================

final_df["stations"]="WMSA&WMKK"
print("Shape:", df.shape)
print("\nData Types:")
print(final_df.dtypes)
print("\nMissing Values:")
print(final_df.isnull().sum())
print("\nUnique Values:")
print(final_df.nunique())
pd.set_option('display.max_columns', None)  # Show all columns
print("\nStatistical Summary:")
print(final_df.describe())
output_folder = 'Temperature'
final_df['year'] = pd.to_datetime(final_df['datetime']).dt.year
# for year in range(2013, 2025):
#     # Filter data for the year
#     yearly_data = final_df[final_df['year'] == year]
#
#     if yearly_data.empty:
#         continue  # skip years with no data
#
#     # Plot temperature as a line plot
#     plt.figure(figsize=(12, 4))
#     plt.plot(yearly_data['datetime'], yearly_data['temp'], label='Temperature', color='orange')
#     plt.title(f'Temperature Over Time - {year}')
#     plt.xlabel('Date')
#     plt.ylabel('Temperature (°C)')
#     plt.grid(True)
#     plt.tight_layout()
#
#     # Save plot
#     file_path = os.path.join(output_folder, f'temp_{year}.png')
#     plt.savefig(file_path)
#     plt.close()  # Close the plot to free memory

final_df=convertToMetric(final_df)
pd.set_option('display.max_columns', None)  # Show all columns
pd.set_option('display.width', 200)  # Increase the display width
print("final dataframe")
print(final_df.head())
print(final_df.shape)
# exit()
# final_df.to_csv('out.csv')
select= final_df.groupby("datetime", as_index=False).sum().sort_values(by="datetime", ascending=True)
select['count'] = final_df.groupby('datetime').size().values
countMoreThan1 = select[select['count'] > 1]
countMoreThan1['datetime'] = pd.to_datetime(countMoreThan1['datetime'])
counts = countMoreThan1.groupby([countMoreThan1['datetime'].dt.year, countMoreThan1['datetime'].dt.month])['datetime'].count()
for (year, month), count in counts.items():
    print(f"{year}-{month:02d}: {count} ")
print("after group by")
print(select)

DatetimeOnly=pd.DataFrame()
DatetimeOnly["datetime"]=select["datetime"]
DatetimeOnly["stations"]=select["stations"]
DatetimeOnly["datetime"] = pd.to_datetime(DatetimeOnly["datetime"], errors="coerce")
print("datetime")
print(DatetimeOnly)

DatetimeOnly["Year"] = DatetimeOnly["datetime"].dt.year
DatetimeOnly["Month"] = DatetimeOnly["datetime"].dt.month
DatetimeOnly["Day"] = DatetimeOnly["datetime"].dt.day
DatetimeOnly["stations"]="WMSA&WMKK"
duplicates = DatetimeOnly[DatetimeOnly['datetime'].duplicated()]
print("Duplicate dates:")
print(duplicates)
Datecheck = DatetimeOnly.set_index("datetime")
full_range = pd.date_range(start=Datecheck.index.min(), end=Datecheck.index.max(), freq='D')
missing_dates = full_range.difference(Datecheck.index)
print("Missing dates:", missing_dates)
count_df = DatetimeOnly.groupby(["Year","Month","stations"]).size().reset_index(name="Count")

#count_df = DatetimeOnly.groupby(["stations"]).size().reset_index(name="Count")
print(count_df)
countlist=count_df.values.tolist()
# Display the final merged DataFrame
print(final_df.columns)
final_df.to_csv('out.csv')
# for i in countlist:
#     print(i)