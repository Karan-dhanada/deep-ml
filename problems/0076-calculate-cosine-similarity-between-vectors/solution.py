import numpy as np

def cosine_similarity(v1, v2):
    
    if (v1.shape != v2.shape):
        raise ValueError("Both input vectors must have the same shape")

    
    dot_product = np.dot(v1,v2)

    norm_a = np.linalg.norm(v1)
    norm_b = np.linalg.norm(v2)

    if norm_a == 0 or norm_b == 0:
      raise ValueError("Cosine similarity is undefined for zero vectors")

    cosine_sm = dot_product / (norm_a * norm_b)

    return float(cosine_sm)
    