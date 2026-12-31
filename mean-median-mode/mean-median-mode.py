from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    n = len(x)
    mean = (1/n)*(np.sum(x))
    sx = sorted(x)
    if(n%2==0):
        median = float((sx[n//2-1]+ sx[(n//2)])/2)
    else:
        median =float( sx[n//2])
    counts = Counter(x)
    maxf = max(counts.values())
    mode = float(min(val for val, count in counts.items() if count == maxf))
    ans = { "mean" : mean ,"median": median, "mode" : mode}
    return ans