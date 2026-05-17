from datetime import datetime

start_date = datetime(2013, 1, 1)
end_date = datetime(2024, 12, 31)

delta = end_date - start_date
delta=delta.days + 1
TotalhourData=delta*24
print(TotalhourData)  # Add 1 to include both start and end dates