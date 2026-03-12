import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import truncnorm
import math

df= pd.read_excel("a.xlsx")

x=df['Total'].to_numpy()
x=x[1:126]

mean=np.nanmean(x)
var=np.nanvar(x)

mu = mean
print(mu)
sigma = math.sqrt(var)
low, high = 0, 65
a, b = (low - mu) / sigma, (high - mu) / sigma

scores = truncnorm.rvs(a, b, loc=mu, scale=sigma, size=128)

plt.figure(figsize=(8, 5))
plt.hist(scores, bins=60,color='green', edgecolor='black')

plt.title("Distribution of Exam Scores")
plt.xlabel("Score")
plt.ylabel("Frequency (Number of Students)")

plt.show()

plt.figure(figsize=(8, 5))
plt.hist(x, bins=60,color='green', edgecolor='black')

plt.title("Distribution of Exam Scores")
plt.xlabel("Score")
plt.ylabel("Frequency (Number of Students)")

plt.show()