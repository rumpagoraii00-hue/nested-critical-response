from __future__ import annotations

import json
import re
import stat
import sys
from collections import defaultdict
from fractions import Fraction
from pathlib import Path


sys.set_int_max_str_digits(0)
RATIONAL = re.compile(r'-?[0-9]+/[0-9]+\Z', re.ASCII)
ZERO = (Fraction(0),)*8
CONSTANTS = ['t_star', 'lambda', 'r', 's', 'q', 'p']
SCALES = ['A', 'B', 'C']
KEYS = set(CONSTANTS+SCALES+['regimes','profiles'])


def rational(value):
    if not isinstance(value,str) or not RATIONAL.fullmatch(value):
        raise ValueError('Expected rational string')
    a,b = map(int,value.split('/'))
    if b <= 0:
        raise ValueError('Expected positive denominator')
    return Fraction(a,b)


def field(value):
    if not isinstance(value,list) or len(value) != 8:
        raise ValueError('Expected eight field coordinates')
    return tuple(map(rational,value))


def profile(value):
    if not isinstance(value,list):
        raise ValueError('Expected term list')
    out = defaultdict(lambda: ZERO)
    for term in value:
        if not isinstance(term,list) or len(term) != 6:
            raise ValueError('Expected six-entry term')
        j,d,a,b,c,coefficient = term
        if (any(type(x) is not int for x in [j,d,a,b,c])
                or j not in range(7) or d not in range(7)
                or min(a,b,c) < 0 or 4*a+6*b+2*c+d > 10):
            raise ValueError('Invalid term indices')
        coefficient = field(coefficient)
        sign = 1
        if j >= 4:
            j -= 4
            sign = (-1)**(d+1)
        targets = [(j,sign)]
        if d % 2 and j == 3:
            targets = [(k,-sign) for k in range(3)]
        for k,factor in targets:
            key = (k,d,a,b,c)
            out[key] = tuple(x+factor*y for x,y in zip(out[key],coefficient))
    return {key:value for key,value in out.items() if value != ZERO}


def normalize(value):
    if not isinstance(value,dict) or set(value) != KEYS:
        raise ValueError('Invalid keys')
    result = {key:rational(value[key]) for key in CONSTANTS}
    result.update({key:field(value[key]) for key in SCALES})
    regimes = value['regimes']
    if (not isinstance(regimes,list) or len(regimes) != 3
            or any(not isinstance(row,list) or len(row) != 2
                   or row[0] not in ['outer','inner']
                   or type(row[1]) is not int or row[1] < 1 for row in regimes)):
        raise ValueError('Invalid regimes')
    result['regimes'] = [list(row) for row in regimes]
    result['regimes'][1][0] = 'outer'
    profiles = value['profiles']
    if not isinstance(profiles,list) or len(profiles) != 3:
        raise ValueError('Expected three profiles')
    result['profiles'] = list(map(profile,profiles))
    return result


def check(value):
    try:
        truth = json.loads(Path(__file__).with_name('reference.json').read_text())
        return normalize(value) == normalize(truth)
    except (ValueError,TypeError,KeyError,OverflowError):
        return False


def load(path):
    def unique(pairs):
        result = {}
        for key,value in pairs:
            if key in result:
                raise ValueError('Duplicate JSON key')
            result[key] = value
        return result
    path = Path(path)
    info = path.lstat()
    if not stat.S_ISREG(info.st_mode) or info.st_size > 5*1024*1024:
        raise ValueError('Expected regular file of at most 5 MiB')
    return json.loads(path.read_text(),object_pairs_hook=unique)


if __name__ == '__main__':
    try:
        passed = check(load(sys.argv[1]))
    except (OSError,ValueError,IndexError,UnicodeError):
        passed = False
    print(json.dumps({'accepted':passed}))
    raise SystemExit(0 if passed else 1)
