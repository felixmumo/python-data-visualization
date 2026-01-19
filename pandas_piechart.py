#pandas py chart
import pandas as pd
import matplotlib.pyplot as plt
data = {'Category': ['A', 'B', 'C', 'D'],
        'Values': [23, 45, 56, 78]}
df = pd.DataFrame(data)
df.plot.pie(y='Values', labels=df['Category'], autopct='%1.1f%%', startangle=90)
plt.title('Category Distribution')
plt.ylabel('')
plt.show()
#average of the data used
average_value = df['Values'].mean()
print("The average value is:", average_value)
#pandas py chart