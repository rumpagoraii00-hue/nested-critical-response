from __future__ import annotations

import argparse
from copy import deepcopy
from fractions import Fraction
from functools import lru_cache
import json
from pathlib import Path
import time

import mpmath as mp


POINTS = (
    ("0", "0", "0"), ("0.05", "0", "0"), ("-0.05", "0", "0"),
    ("0", "0.05", "0"), ("0", "-0.05", "0"),
    ("0", "0", "0.05"), ("0", "0", "-0.05"),
    ("0.05", "0.05", "0.05"), ("-0.05", "0.05", "-0.05"),
)
ORDERS = (4095, 16383, 65535)
REMAINDER_LIMIT = mp.mpf("0.08")


def rational(value):
    value = Fraction(value)
    return mp.mpf(value.numerator)/value.denominator


def field(value):
    gamma = mp.root(mp.mpf(560)/81, 8)
    return sum(rational(coefficient)*gamma**j for j, coefficient in enumerate(value))


@lru_cache(maxsize=None)
def finite_value(N, u_text, v_text, w_text, constants):
    u, v, w = map(mp.mpf, (u_text, v_text, w_text))
    t_star, lam, r, s, q, p = map(rational, constants)
    a = mp.mpf(3)/5+u*mp.power(N, -r)
    b = 1+lam*u*mp.power(N, -r)+v*mp.power(N, -s)
    t = t_star+w*mp.power(N, -q)
    E = 1-b+a-mp.mpf(1)/7
    outer = (1, -b, a, -mp.mpf(1)/7)
    k = (N-1)//2
    coefficients = [E**N]
    for j in range(1, k+1):
        coefficients.append(-sum(outer[l]*(j-l+N*l)*coefficients[j-l]
                                 for l in range(1, min(3, j)+1))/j)
    weight = mp.mpf(1)
    total = mp.mpf(0)
    for l in range(k+1):
        total += weight*coefficients[k-l]
        weight *= t*(3*l+1)*(3*l+2)*(3*l+3)/((l+1)*(2*l+1)*(2*l+2))
    return mp.power(N, p-1)*total


@lru_cache(maxsize=None)
def ray(U, V, W, index, moment):
    direction = mp.exp(1j*mp.pi*(1+2*index)/8)

    def integrand(radius):
        z = radius*direction
        shifted = z*z+W
        exponent = shifted**4/8-U*shifted**2/2-V*shifted
        return direction*z**moment*mp.exp(exponent)

    return mp.quad(integrand, [0, .5, 1, 1.5, 2, 3, 4])


def profiles(reference, point):
    u, v, w = map(mp.mpf, point)
    U, V, W = field(reference["A"])*u, field(reference["B"])*v, field(reference["C"])*w
    output = []
    for profile in reference["profiles"]:
        value = mp.mpc(0)
        for cycle, moment, i, j, k, coefficient in profile:
            scale = field(coefficient)*u**i*v**j*w**k
            if scale:
                integral = (ray(U, V, W, cycle+1, moment)-ray(U, V, W, cycle, moment))/(2j*mp.pi)
                value += scale*integral
        output.append(value)
    return output


def evaluate(reference, stop_early=False):
    constants = tuple(reference[key] for key in ("t_star", "lambda", "r", "s", "q", "p"))
    rows = []
    passed = True
    for point in POINTS:
        functions = profiles(reference, point)
        for N in ORDERS:
            eps = mp.power(N, -mp.mpf(1)/8)
            finite = finite_value(N, *point, constants)
            approximation = sum(function*eps**j for j, function in enumerate(functions))
            scaled_error = abs(finite-approximation)/eps**3
            ok = mp.isfinite(scaled_error) and scaled_error < REMAINDER_LIMIT
            rows.append({"point": list(point), "N": N, "passed": bool(ok),
                         "scaled_remainder": mp.nstr(scaled_error, 18)})
            passed = passed and ok
            if stop_early and not ok:
                return False, rows
    return bool(passed), rows


def scale_coefficients(profile, factor):
    for term in profile:
        term[5] = [str(Fraction(value)*factor) for value in term[5]]


def mutations(reference):
    variants = {}
    for key in ("A", "B", "C"):
        changed = deepcopy(reference)
        changed[key] = [str(2*Fraction(value)) for value in changed[key]]
        variants[f"double_scale_{key}"] = changed
    changed = deepcopy(reference)
    scale_coefficients(changed["profiles"][0], -1)
    variants["leading_sign"] = changed
    changed = deepcopy(reference)
    changed["profiles"][0][0][0] = (changed["profiles"][0][0][0]+1) % 4
    variants["leading_cycle"] = changed
    changed = deepcopy(reference)
    changed["profiles"][2] = []
    variants["missing_F2"] = changed
    changed = deepcopy(reference)
    scale_coefficients(changed["profiles"][2], -1)
    variants["F2_sign"] = changed
    return variants


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--reference", type=Path, default=Path(__file__).with_name("reference.json"))
    parser.add_argument("--output", type=Path)
    parser.add_argument("--mutations", action="store_true")
    args = parser.parse_args()
    mp.mp.dps = 80
    started = time.perf_counter()
    reference = json.loads(args.reference.read_text())
    passed, rows = evaluate(reference)
    mutation_results = {}
    if args.mutations:
        for name, variant in mutations(reference).items():
            accepted, mutation_rows = evaluate(variant, stop_early=True)
            mutation_results[name] = {"rejected": not accepted, "last_case": mutation_rows[-1]}
            passed = passed and not accepted
    result = {"passed": passed, "cases": len(rows), "rows": rows,
              "mutation_results": mutation_results, "elapsed_seconds": time.perf_counter()-started,
              "reference": str(args.reference), "precision_decimal_digits": mp.mp.dps,
              "author_check_only": "The scaled remainder bound is a reference consistency check, not the task grading tolerance."}
    if args.output:
        args.output.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if passed else 1)


if __name__ == "__main__":
    main()
