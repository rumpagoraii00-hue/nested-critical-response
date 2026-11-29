from __future__ import annotations

import argparse
import json
import time
from fractions import Fraction
from pathlib import Path


BOUND = 10
PRIMES = (1000000007, 1000000009)
QZ = {(0, 0, 0, 7): 1, (0, 0, 1, 5): 3,
      (0, 0, 2, 3): 3, (1, 0, 0, 3): -2,
      (0, 0, 3, 1): 1, (1, 0, 1, 1): -2,
      (0, 1, 0, 1): -2}


def add(*polynomials):
    result = {}
    for value in polynomials:
        for key, coefficient in value.items():
            result[key] = result.get(key, Fraction(0)) + coefficient
    return {key: value for key, value in result.items() if value}


def multiply(left, right):
    result = {}
    for a, x in left.items():
        for b, y in right.items():
            key = tuple(i+j for i, j in zip(a, b))
            result[key] = result.get(key, Fraction(0)) + x*y
    return {key: value for key, value in result.items() if value}


def dz(polynomial):
    return {(u, v, w, d-1): coefficient*d
            for (u, v, w, d), coefficient in polynomial.items() if d}


def reduce_polynomial(polynomial):
    value = add(polynomial)
    while value:
        key = max(value, key=lambda key: key[3])
        if key[3] < 7:
            break
        u, v, w, d = key
        term = {(u, v, w, d-7): -value[key]}
        value = add(value, dz(term), multiply(QZ, term))
    return value


def normalize(cycle_polynomials):
    result = {}
    for cycle, polynomial in cycle_polynomials.items():
        if type(cycle) is not int or cycle not in range(7):
            raise ValueError('Cycle must be from 0 to 6')
        for (u, v, w, d), coefficient in reduce_polynomial(polynomial).items():
            j = cycle
            if j >= 4:
                j -= 4
                coefficient *= (-1)**(d+1)
            targets = [(j, coefficient)]
            if d % 2 and j == 3:
                targets = [(i, -coefficient) for i in range(3)]
            for j, coefficient in targets:
                key = (j, d, u, v, w)
                result[key] = result.get(key, Fraction(0)) + coefficient
    return {key: value for key, value in result.items() if value}


def normalization_checks():
    count = 0
    for degree in range(18):
        p = {(0, 0, 0, degree): 1, (1, 0, 0, degree): 1,
             (0, 1, 1, degree): 1}
        assert reduce_polynomial(add(dz(p), multiply(QZ, p))) == {}
        count += 1
    for degree in range(7):
        for j in range(3):
            assert normalize({j+4: {(0, 0, 0, degree): 1},
                              j: {(0, 0, 0, degree): -(-1)**(degree+1)}}) == {}
            count += 1
        if degree % 2:
            assert normalize({j: {(0, 0, 0, degree): 1} for j in range(4)}) == {}
            count += 1
    expected = {(0, 0, 0, 0): -1, (0, 0, 1, 6): -3,
                (0, 0, 2, 4): -3, (1, 0, 0, 4): 2,
                (0, 0, 3, 2): -1, (1, 0, 1, 2): 2,
                (0, 1, 0, 2): 2}
    assert reduce_polynomial({(0, 0, 0, 8): 1}) == expected
    count += 1
    for degree in range(11):
        assert all(4*u+6*v+2*w+d <= degree
                   for u, v, w, d in reduce_polynomial({(0, 0, 0, degree): 1}))
    return {'identities_passed': count, 'weighted_bound_preserved': True}


def columns():
    return [(r, d, i, j, k)
            for r in range(7) for d in range(r % 2, 7, 2)
            for i in range(BOUND//2+1) for j in range(BOUND//4+1)
            for k in range(BOUND//6+1)
            if 2*i+4*j+6*k+d <= BOUND]


def jet(row, column, prime):
    a, b, c = row
    r, d, i, j, k = column
    if a < i or b < j or c < k:
        return 0
    m = 6*(a-i)+4*(b-j)+2*(c-k)+d
    if m < r or (m-r) % 8:
        return 0
    value = pow(6, i, prime)*pow(4, j, prime)*pow(2, k, prime) % prime
    for order, power in ((a, i), (b, j), (c, k)):
        for q in range(power):
            value = value*(order-q) % prime
    t = (m-r)//8
    for q in range(t):
        value = value*(r+1+8*q) % prime
    if (a+b+c-i-j-k+t) % 2:
        value = -value % prime
    return value


def rank_certificate(cols, prime):
    basis = []
    pivots = []
    selected = []
    product = 1
    ranks = {}
    for total in range(25):
        for a in range(total+1):
            for b in range(total-a+1):
                key = (a, b, total-a-b)
                row = [jet(key, col, prime) for col in cols]
                for pivot, old in zip(pivots, basis):
                    scale = row[pivot]
                    if scale:
                        row[pivot:] = [(x-scale*y) % prime
                                       for x, y in zip(row[pivot:], old[pivot:])]
                pivot = next((i for i, value in enumerate(row) if value), None)
                if pivot is not None:
                    value = row[pivot]
                    product = product*value % prime
                    inverse = pow(value, -1, prime)
                    row[pivot:] = [x*inverse % prime for x in row[pivot:]]
                    pivots.append(pivot)
                    basis.append(row)
                    selected.append(key)
        ranks[total] = len(basis)
        if len(basis) == len(cols):
            break
    if len(basis) != len(cols):
        raise AssertionError(f'Incomplete rank: {len(basis)}/{len(cols)}')
    inversions = sum(pivots[i] > pivots[j] for i in range(len(pivots))
                     for j in range(i+1, len(pivots)))
    determinant = product * (-1 if inversions % 2 else 1) % prime
    assert determinant
    return {'prime': prime, 'rank': len(basis), 'jet_degree': max(ranks),
            'selected_rows': selected, 'pivot_columns': pivots,
            'determinant_mod_prime': determinant, 'rank_history': ranks}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output')
    args = parser.parse_args()
    start = time.perf_counter()
    cols = columns()
    normal = normalization_checks()
    certificates = [rank_certificate(cols, p) for p in PRIMES]
    result = {'passed': True, 'weighted_bound': BOUND, 'columns': cols,
              'basis_size': len(cols), 'normalization': normal,
              'certificates': certificates, 'wall_seconds': time.perf_counter()-start}
    if args.output:
        Path(args.output).write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({'passed': True, 'basis_size': len(cols),
                      'normalization': normal,
                      'rank_results': [{k: c[k] for k in
                          ('prime', 'rank', 'jet_degree', 'determinant_mod_prime')}
                          for c in certificates],
                      'wall_seconds': result['wall_seconds']}, indent=2))


if __name__ == '__main__':
    main()
