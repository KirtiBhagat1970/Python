#columns patient1 patient2 patient3
#row: three illustarative reading of heart rate
import numpy as np
h_rate=np.array([[72,76,79],
                 [74,85,90],
                 [73,82,78]])
print("Average heart rate of each patient:",h_rate.mean(axis=0))

print("Highest reading for each patient:",h_rate.max(axis=0))

print("Highest reading above threshold value 80:",h_rate[h_rate > 80])
