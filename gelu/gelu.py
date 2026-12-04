import math as ma
import numpy as np

def gelu(x: list) -> np.ndarray:
    x = np.asarray(x, dtype=float)
    # ans = []
    erf = np.vectorize(ma.erf)
    return x/2*(1+erf(x/np.sqrt(2)))