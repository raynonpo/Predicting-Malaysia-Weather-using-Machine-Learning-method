import pandas as pd
import plotly.express as px

# Define tasks with sequencing and parallelism
df = pd.read_csv("Ganttchart.csv")

# df = pd.DataFrame(data)
# df = pd.DataFrame([
#     {"Task": "Task A", "Start": "2024-04-01", "Finish": "2024-04-05", "Resource": "Phase 1"},
#     {"Task": "Task B", "Start": "2024-04-06", "Finish": "2024-04-10", "Resource": "Phase 2"},
#     {"Task": "Task C", "Start": "2024-04-02", "Finish": "2024-04-07", "Resource": "Parallel Task"},
# ])
# Create Gantt chart
df['Start'] = pd.to_datetime(df['Start'], format="%d/%m/%Y")
df['Finish'] = pd.to_datetime(df['Finish'], format="%d/%m/%Y")
df['Duration']=df['Duration'].astype(str)+" days"
fig = px.timeline(df, x_start="Start", x_end="Finish", y="Task",text="Duration", title="Gantt Chart: Predicting Malaysia Weather using Machine Learning method")
fig.update_yaxes(categoryorder="total ascending")
print("there")
fig.update_traces(textposition="inside")  # Options: inside, outside, auto
print("amoment")
for d in fig.data:
    d.textposition = 'outside'
fig.show()