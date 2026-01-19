#pandas chart
import pandas as pd
import matplotlib.pyplot as plt
data = {'Year': [2018, 2019, 2020, 2021, 2022],
        'Sales': [2500, 2700, 3000, 3200, 3500]}
df = pd.DataFrame(data)
df.plot(x='Year', y='Sales', kind='line', marker='o')
plt.title('Yearly Sales')
plt.xlabel('Year')
plt.ylabel('Sales')
plt.grid(True)
plt.show()
#pandas chart