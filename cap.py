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
weather_map2 = {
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

def get_boxplot_whiskers(data):
    q1 = data.quantile(0.25)
    q3 = data.quantile(0.75)
    iqr = q3 - q1
    lower_whisker = data[data >= (q1 - 1.5 * iqr)].min()
    upper_whisker = data[data <= (q3 + 1.5 * iqr)].max()
    return lower_whisker, upper_whisker
# Set plot style

def get_boxplot_whiskers(series):
    """Return lower and upper whiskers based on 1.5*IQR rule."""
    Q1 = series.quantile(0.25)
    Q3 = series.quantile(0.75)
    IQR = Q3 - Q1
    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR
    return lower, upper
df_capped = df.copy()

for col in df.columns:
    if col not in ['datetime', 'year', 'month', 'day', 'month_day'] and pd.api.types.is_numeric_dtype(df[col]):
        target_column = col

        # Apply year-wise capping based on whiskers
        def cap_yearly(group):
            lower, upper = get_boxplot_whiskers(group[target_column])
            group[target_column] = group[target_column].clip(lower, upper)
            return group


        exclude_from_capping=["precip","precipprob","cloudcover","humidity","icon","severerisk"]
        if target_column not in exclude_from_capping:
            df = df.groupby('year', group_keys=False).apply(cap_yearly)

        # Plotting
        sns.set(style="whitegrid")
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

        filename = f"boxplot after cap\\Boxplot for {target_column}.jpeg"
        plt.savefig(filename, format='jpeg', dpi=300)
        plt.close()
        df.to_csv("cap.csv")