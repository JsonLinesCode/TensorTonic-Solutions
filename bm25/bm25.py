import math
from collections import Counter
import numpy as np

def bm25_score(query_tokens: list[str], docs: list[list[str]], k1: float = 1.2, b: float = 0.75) -> np.ndarray:
    """
    Returns a NumPy array with one score per document.
    """
    counters = []
    lengths = np.array([len(doc) for doc in docs])
    N = len(docs)
    scores = np.zeros(N)

    avgdl = np.mean(lengths)
    df_counter = Counter()
    for doc in docs:
        doc_counter = Counter(doc)
        counters.append(doc_counter)
        df_counter.update(set(doc))
    for doc_i, doc in enumerate(docs):
        D=len(doc)
        score = 0
        doc_counter = counters[doc_i]
        for t in query_tokens:
            df= df_counter[t]
            idf = math.log(((N-df+0.5)/(df+0.5))+1)
            score+=idf*((doc_counter[t]*(k1+1))/(doc_counter[t]+k1*(1-b+b*D/avgdl)))
        scores[doc_i]=score
    print(scores)
    return scores
        
        
   