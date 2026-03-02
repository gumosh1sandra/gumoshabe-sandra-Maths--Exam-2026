# 1a
import numpy as np
X= np.array([[25, 5], [5, 26], [3,7]])
shape=np.shape(X)
print(shape)
# transpose
x_t=X.transpose
print(x_t)
# b
n_d=np.array([[25, 5], [5, 26], [3,7]])@3
n_d=X@3
print(n_d)

# c
A=([[3,4], [5,6], [7,8]])
X=([[25, 5], [5, 26], [3,7]])
AX=A@X

# d
inverse=np.linalg.inv(AX)
print(inverse)


# 2a
average=5
random_samples=(average,1000)
print(random_samples)

# b
M=np.mean(random_samples)
print(M)

var=np.var(random_samples)
print(var)

# c
import matplotlib.pyplot  as plt
plt.hist()















