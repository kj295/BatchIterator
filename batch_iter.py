import numpy as np

def batch_iterator(X, y=None, batch_size=64):
    length = X.shape[0]
    batches=[]

    for i in range(0,length,batch_size):
        x = X[i:i+batch_size]
        
        if y is not None:
            Y = y[i:i+batch_size]
            batches.append([x.tolist(),Y.tolist()])
        else:
            batches.append(x.tolist())
    return batches

