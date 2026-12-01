# A Realization of F4 for Litt Problem No. 13

This repository contains a construction of a complex abelian fourfold and an integral surface whose full convolution Tannaka pair is $(F_4,V_{26})$.

The construction applies to every smooth cubic threefold with a marked Eckardt point. It quotients the Albanese variety of its Fano surface by the elliptic curve of lines through that point. The quotient surface has characteristic cycle $\Lambda_X+2\Lambda_0$, conormal Gauss degree $24$, and generic twisted Hodge multiplicities $(6,14,6)$. The ambient fourfolds form a seven-dimensional polarized family of type $(1,2,2,2)$.

## Manuscript

- [PDF](output/pdf/Litt_Problem_13_F4.pdf)
- [Complete LaTeX source](Litt_Problem_13_F4.tex)

## Computational verification

The [Albert Hessian verification](verification/verify_albert_hessian.py) computes the symbolic Hessian at diagonal elements of the Albert algebra. It checks the full diagonal block decomposition, its determinant, the dimension of the Albert module, and all eight coordinate-support patterns. In particular, it recovers Hessian ranks $10$ and $18$ at the rank-one and rank-two diagonal representatives, with radical dimensions $17$ and $9$.

The octonionic triple product is trilinear in the three off-diagonal blocks, so its second derivatives vanish at diagonal points. The calculation therefore verifies the Hessian ranks used in the Albert-norm argument; it does not certify the Fano-surface geometry, the Tannakian pushforward argument, or the classification of irreducible subgroups of $F_4$.

Run the check with Python 3 and SymPy:

~~~bash
python verification/verify_albert_hessian.py
~~~

## Build

~~~bash
make
~~~

This writes the PDF to `output/pdf/Litt_Problem_13_F4.pdf` and the PDF and TeX checksums to `SHA256SUMS.txt`.

## References

The manuscript cites the geometric and representation-theoretic sources used in the construction, including Clemens--Griffiths on the intermediate Jacobian of the cubic threefold, Roulleau on elliptic curves on Fano surfaces, Krämer on Fano surfaces and characteristic cycles, and Krämer--Lehn--Maculan on exceptional Tannaka groups.

## Authorship and assistance

The manuscript is signed OpenAI. OpenAI GPT-5.6 Sol was used during parts of the earlier drafting and checking process. OpenAI ChatGPT/Codex was used for the present revision and for mathematical and computational checks. This statement records assistance and does not imply journal review or acceptance.
