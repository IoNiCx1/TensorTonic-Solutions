import math

def selu(x: list) -> list:
    x = np.asarray(x,dtype = float)
    l = 1.0507
    a = 1.6733
    ans = []
    for i in range(len(x)):
        if x[i]>0:
            ans.append(x[i]*l)
        else:
            ans.append(l*a*(np.exp(x[i])-1))
    return ans