from envtest import create_df
import numpy as np 

data = np.random.rand(10, 3)
columns = ['A', 'B', 'C']
df = create_df(data, columns)
print(df)