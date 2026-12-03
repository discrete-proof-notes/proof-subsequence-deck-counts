from itertools import combinations
from math import comb


def deck(n, ones, k):
    # Binary heap indexing keeps all words of length j at [2**j, 2**(j+1)).
    counts = [0]*(2**(k+1))
    counts[1] = 1
    for pos in range(n):
        bit = int(pos in ones)
        for i in range(2**k-1,0,-1):
            counts[2*i+bit] += counts[i]
    return tuple(counts[2**k:])


for k in (3,4):
    for n in range(k, 24):
        decks = {deck(n, set(ones), k) for ones in combinations(range(n), k)}
        width,step = (2,4) if k==3 else (3,10)
        pairs = sum(n-k-step*t-width*c+1 for t in range(1,(n-k)//step+1)
                    for c in range((n-k-step*t)//width+1))
        assert len(decks) == comb(n,k)-pairs
    print("direct decks agree for k =", k, "through n = 23")
