# Counting third- and fourth-order decks at fixed weight

[Original question / 原题](https://doi.org/10.3934/amc.2021032)

The k-deck lists the multiplicities of every length-k scattered subsequence. Let D(k,k,n) be the number of different k-decks among binary words of length n with exactly k ones. We prove Conjecture 1 of Chrisnata et al. and also give the corresponding fourth-order count:

    ∑ D(3,3,n)xⁿ = x³/(1−x)⁴ − x⁷/[(1−x)²(1−x²)(1−x⁴)],
    ∑ D(4,4,n)xⁿ = x⁴/(1−x)⁵ − x¹⁴/[(1−x)²(1−x³)(1−x¹⁰)].

The first generating function was proposed by the original authors. Angal et al. subsequently derived necessary gap equations, gave an example of fourth-order ambiguity, and proved uniqueness for every diagonal order k≥5. We use those results explicitly. [Chrisnata et al., §5.3, Conjecture 1](https://doi.org/10.3934/amc.2021032) · [Angal et al., §3.1 and Remark 3.2](https://arxiv.org/html/2610.41110v1#S3.SS1)

## Three ones

Write (a,b,c,d) for the four successive zero-run lengths, including the two ends. The counts of 011, 101, 110 are 3a+b, 2b+2c, c+3d. Thus another vector giving the same three counts differs by (t,−3t,3t,−t). The three prefix zero counts before the ones are a, a+b, a+b+c. The number of copies of 001 is the sum of the binomial coefficient with lower entry 2 applied to those three prefix counts. The shift changes them by t,−2t,t and changes their binomial sum by t(c−b+3t).

For a nonzero collision orient the pair so that t>0. Then b=c+3t, and nonnegativity requires d≥t. These conditions suffice. The sum of the prefix counts is preserved. If Z is the total number of zeros and s a prefix count, then binom(Z−s,2)=binom(s,2)−(Z−1)s+binom(Z,2). Thus the 100 counts agree too. The remaining one-one pattern 010 is determined because the counts of 001, 010 and 100 sum to 3 binom(Z,2). The counts of 000 and 111 depend only on length and weight.

For each given vector the equation t(c−b+3t)=0 admits at most one nonzero partner in either direction. Hence the number of decks is the number of words minus the number of unordered colliding pairs. The pair parameters a,c,d−t≥0 and t≥1 have total length 3+a+2c+(d−t)+4t. Summing proves the first formula.

## Four ones

Write the five gaps as g₀,…,g₄, and orient a collision so t=g₀′−g₀>0. The one-zero pattern counts give the gap differences t(1,−4,6,−4,1), by equation (1) of Angal et al. Their equations (2) and (3), obtained from the counts of 0011 and 001 and valid here by direct substitution of s=4, give g₂=g₁−5t and g₃=g₁. Thus the two gap vectors must be

    (a, c+5t, c,    c+5t, e),
    (a+t, c+t, c+6t, c+t, e+t).

Conversely start with the equivalent pair of their Remark 3.2, which has a=c=e=0 and t=1. Replace each 0 by t zeros. Then replace each 1 by a 1 followed by c zeros. Delete the final common c zeros and prefix a common a zeros and suffix e zeros. These operations give exactly the displayed vectors. They preserve deck equality: in the algebra of noncommuting polynomials in X₀,X₁, truncated after degree 4, a word w is encoded by the ordered product of factors (1+X_b) over its letters b. Its coefficients count all subsequences through length 4. The shorter counts are determined by the 4-deck at fixed length by double-counting extensions. A substitution replaces X_b by the encoding of the substituted word minus 1, which preserves equality in this truncated algebra. A common prefix or suffix has constant coefficient 1 and is invertible, so it can also be cancelled.

The necessary relation determines the unique nonzero signed shift t=(g₁−g₂)/5 from either member. The lengths of the oriented pairs are 4+a+3c+10t+e, with a,c,e≥0 and t≥1. Subtracting the resulting pair series from the series for all words proves the second formula. The accompanying checker computes decks directly from their subsequence multiplicities. AI-assisted proof for independent review.


## Reproduce

- `python batch3-subsequence-decks-check.py`
