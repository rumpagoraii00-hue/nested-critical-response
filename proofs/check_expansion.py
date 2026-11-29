from __future__ import annotations

import json
from pathlib import Path
import time

import sympy as sp


eps, z, gamma = sp.symbols("eps z gamma", nonzero=True)
u, v, w, lam = sp.symbols("u v w lam")
U, V, W = sp.symbols("U V W")
GAMMA8 = sp.Rational(560, 81)


def field_reduce(expression):
    output = 0
    for term in sp.Add.make_args(sp.expand(expression)):
        power = term.as_powers_dict().get(gamma, sp.Integer(0))
        if not power.is_Integer:
            raise ValueError(power)
        quotient, remainder = divmod(int(power), 8)
        output += term / gamma**power * GAMMA8**quotient * gamma**remainder
    return sp.expand(output)


def reduce_moments(expression, phase_derivative):
    polynomial = sp.Poly(sp.expand(expression), z)
    reductions = []
    while polynomial.degree() >= 7:
        degree = polynomial.degree()
        coefficient = polynomial.LC()
        inserted_power = degree - 7
        exact_derivative = z**inserted_power * phase_derivative
        if inserted_power:
            exact_derivative += inserted_power*z**(inserted_power-1)
        reductions.append(coefficient*z**inserted_power)
        polynomial = sp.Poly(sp.expand(polynomial.as_expr() - coefficient*exact_derivative), z)
    primitive = sum(reductions)
    residual = sp.expand(expression-polynomial.as_expr()-sp.diff(primitive, z)-primitive*phase_derivative)
    assert residual == 0
    return polynomial.as_expr(), primitive


def main():
    started = time.perf_counter()
    y = sp.Rational(3, 2) + eps*z/gamma
    t = sp.Rational(4, 27) + w*eps**2
    inner = sp.expand(y-t*y**3)
    a = sp.Rational(3, 5)+u*eps**4
    b = 1+lam*u*eps**4+v*eps**6
    outer = sp.Poly(sp.expand(inner-b*inner**3+a*inner**5-inner**7/7), eps)
    E = 1-b+a-sp.Rational(1, 7)
    delta = sp.Poly(sp.expand(outer.as_expr()-E), eps)
    lambda_value = sp.solve(delta.coeff_monomial(eps**6), lam)[0]
    assert lambda_value == sp.Rational(5, 3)
    coefficients = {j: sp.expand(delta.coeff_monomial(eps**j).subs(lam, lambda_value)) for j in range(11)}
    assert all(coefficients[j] == 0 for j in range(8))
    phase = {j: -coefficients[8+j]/sp.Rational(16, 35) for j in range(3)}
    A = sp.Rational(45, 32)*gamma**4
    B = sp.Rational(81, 128)*gamma**6
    C = sp.Rational(81, 16)*gamma**2
    change = {u: U/A, v: V/B, w: W/C}
    normal = {j: field_reduce(phase[j].subs(change)) for j in range(3)}
    S = z*z+W
    Phi = S**4/8-U*S*S/2-V*S
    assert field_reduce(normal[0]-Phi) == 0
    derivative = sp.diff(Phi, z)
    predicted1 = (z*z+9*W)*derivative/(9*gamma)
    assert field_reduce(normal[1]-predicted1) == 0
    first, first_primitive = reduce_moments(normal[1], derivative)
    second_raw = field_reduce(normal[2]+normal[1]**2/2)
    second, second_primitive = reduce_moments(second_raw, derivative)
    first = field_reduce(first)
    second = field_reduce(second)
    assert field_reduce(first+2*z/(9*gamma)) == 0
    second_scaled = field_reduce(second*gamma**2)
    assert not second_scaled.has(gamma)
    coefficient_table = {}
    for power in range(7):
        coefficient = sp.factor(sp.Poly(second_scaled, z).coeff_monomial(z**power))
        if coefficient:
            coefficient_table[str(power)] = str(coefficient)
    max_degree = max(sp.Poly(coefficient, U, V, W).total_degree()
                     for coefficient in sp.Poly(second_scaled, z).all_coeffs() if coefficient)
    result = {
        "lambda": str(lambda_value),
        "scales": {"r": "1/2", "s": "3/4", "q": "1/4", "p": "9/8"},
        "gamma8": str(GAMMA8),
        "A": str(A), "B": str(B), "C": str(C),
        "phase0": str(Phi),
        "phase1": str(predicted1),
        "reduced_order1_insertion": str(first),
        "reduced_order2_insertion_times_gamma2": str(second_scaled),
        "order2_coefficient_by_z_power": coefficient_table,
        "order2_max_control_total_degree": int(max_degree),
        "combined_saddle_prefactor": "2/gamma",
        "selected_cycle": "P_d=-C_{3,d}, incoming 9*pi/8 and outgoing 7*pi/8",
        "checks": {"lambda_cancels_orders_below8": True, "phase0_matches": True,
                   "phase1_matches": True, "exact_IBP_residuals_zero": True},
        "elapsed_seconds": time.perf_counter()-started,
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
