# Nested critical response

A nested inverse-function singularity, a global sheet transition and three-control uniform asymptotics.

The exact algebraic answer includes three profiles through the second correction, plus the transition and scaling constants.

- [Problem and exact output contract](PROBLEM.md)
- [Mathematical proof](PROOF.md)
- [Complete answer](answers/certificate.json)
- [Reference construction](solution/solve.py)
- [Exact verification](verify.py)

## Run

Use Python 3.13 with the packages in `requirements.txt`. From this directory:

```sh
python -m pip install -r requirements.txt
python verify.py
```

The checker recomputes the stated certificate conditions. To reconstruct an answer:

```sh
python solution/solve.py --output answers/recomputed.json
```

For a separately written output, run `python verify.py PATH_TO_OUTPUT.json`.

The mathematical references and assumptions are recorded in the proof. Floating-point searches propose candidates; exact or symbolic checks establish the reported conclusions.
