import numpy as np
marks=np.array([[95,100,1,55,68],
        [25,45,63,77,68],
        [32,56,12,90,76]])
marks[(marks > 50) & (marks<=70)] = 3
print(marks)