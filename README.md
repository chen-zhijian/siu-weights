# Transverse growth of Siu-type metrics on a ruled surface

**Zhijian Chen** · Version 1

[Read the paper](papers/paper_v1.pdf) · [LaTeX source](papers/src/main.tex) · [Personal website](https://chen-zhijian.github.io/)

On an elliptic ruled surface, a big and nef line bundle defines Siu-type weights from the full sequence of its complete linear systems. All the weights considered have trivial multiplier ideals at every positive exponent. Their rates of divergence along the fixed section distinguish their singularities.

Write $t=-\log |w|^2$ in a transverse coordinate at that section. For $0<\alpha<1$ the coefficients can produce a weight $-t^\alpha+O(1)$ exactly when $\alpha\le2/3$. Above the threshold the sharp error order is $t^{3\alpha-2}$, with a lower bound along a sequence on each fiber.

## Build the paper

Run the following command from the repository root with Python 3 and pdfLaTeX installed.

```sh
python verification/scripts/build.py
```

The script runs three LaTeX passes, checks the final log for unresolved references, and writes the compiled PDF to `build/main.pdf`. The [licensing notice](LICENSE-NOTICE.md) records the manuscript’s licensing status.
