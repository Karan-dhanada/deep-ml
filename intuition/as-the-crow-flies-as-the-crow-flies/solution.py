import numpy as np
def distance(a, b):
    dist = 0
    if len(a) == 2 and len(b) == 2:
      dist = np.sqrt((b[0] - a[0])**2 + (b[1] - a[1])**2 )
    else:
        dist = np.sqrt((b[0] - a[0])**2 + (b[1] - a[1])**2 + (b[2] - a[2])**2)

    return dist
