import numpy as np

def swish(x: list) -> np.ndarray:
    x = np.asarray(x,dtype = float)
    ans = []
    for i in range(len(x)):
        t = 1/(1+np.exp(-x[i]))
        ans.append(x[i]*t)
    ans  = np.array(ans,dtype = float)
    return ans