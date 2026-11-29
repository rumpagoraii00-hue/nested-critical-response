from __future__ import annotations

import argparse
import json
from pathlib import Path

import sympy as s


def derive():
    y, t, z, e = s.symbols('y t z e')
    u, v, w, lam, g = s.symbols('u v w lam g')
    inner = y-t*y**3
    fold = s.solve([inner-1, s.diff(inner, y)], [t, y])[0]
    tc, yc = fold
    assert tc > 0 and yc > 0
    a = s.Rational(3, 5)+u*e**4
    b = 1+lam*u*e**4+v*e**6
    h = inner-b*inner**3+a*inner**5-inner**7/7
    local = s.Poly(s.expand(h.subs({t:tc+w*e**2, y:yc+e*z})), e)
    difference = s.Poly(s.expand(local.as_expr()-(1-b+a-s.Rational(1, 7))), e)
    lv = s.solve(difference.coeff_monomial(e**6), lam)[0]
    delta = s.Poly(difference.as_expr().subs(lam, lv), e)
    order = min(power[0] for power, coefficient in delta.terms() if coefficient != 0)
    inner_order = next(j for j in range(1,4)
                       if s.diff(inner,y,j).subs({t:tc,y:yc}) != 0)
    outer_order = order//inner_order
    radius = 1-1+s.Rational(3, 5)-s.Rational(1, 7)
    lead = -delta.coeff_monomial(e**order)/radius
    gv = 8*s.Poly(lead.subs({u:0,v:0,w:0}), z).coeff_monomial(z**8)

    def reduce_field(value):
        result = 0
        for term in s.Add.make_args(s.expand(value)):
            power = term.as_powers_dict().get(g, s.Integer(0))
            q, r = divmod(int(power), 8)
            result += term/g**power*gv**q*g**r
        return s.expand(result)

    phases = [reduce_field((-delta.coeff_monomial(e**(order+j))/radius).subs(z,z/g))
              for j in range(3)]
    C = reduce_field(2*s.expand(phases[0]).coeff(z,6).coeff(w,1))
    A = reduce_field(-2*s.expand(phases[0]).coeff(z,4).coeff(u,1))
    B = reduce_field(-s.expand(phases[0]).coeff(z,2).coeff(v,1))
    phi = (z*z+C*w)**4/8-A*u*(z*z+C*w)**2/2-B*v*(z*z+C*w)
    assert reduce_field(phi-phases[0]) == 0
    derivative = s.diff(phi, z)

    def moments(value):
        poly = s.Poly(reduce_field(value), z)
        while poly.degree() >= 7:
            primitive = poly.LC()*z**(poly.degree()-7)
            poly = s.Poly(reduce_field(poly.as_expr()-s.diff(primitive,z)-primitive*derivative), z)
        return reduce_field(poly.as_expr())

    def fraction(value):
        value = s.cancel(value)
        if not value.is_Rational:
            raise ValueError('Expected rational coefficient')
        return f'{s.numer(value)}/{s.denom(value)}'

    def field(value):
        poly = s.Poly(reduce_field(value), g)
        return [fraction(poly.nth(j)) for j in range(8)]

    insertions = [1, phases[1], phases[2]+phases[1]**2/2]
    profiles = []
    for insertion in insertions:
        poly = s.Poly(moments(-2*insertion/g), z,u,v,w)
        profiles.append([[3,d,i,j,k,field(coefficient)]
                         for (d,i,j,k),coefficient in poly.terms() if coefficient])

    return {
        't_star':fraction(tc), 'lambda':fraction(lv),
        'r':fraction(1-s.Rational(2,outer_order)),
        's':fraction(1-s.Rational(1,outer_order)),
        'q':fraction(s.Rational(inner_order,order)), 'p':fraction(1+s.Rational(1,order)),
        'A':field(A), 'B':field(B), 'C':field(C),
        'regimes':[['outer',outer_order],['outer',order],['inner',inner_order]],
        'profiles':profiles,
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=Path('answers/certificate.json'))
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(derive(), indent=2)+'\n')
