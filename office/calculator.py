"""Bounded decimal arithmetic; never evaluates expressions."""
from decimal import Decimal, localcontext, InvalidOperation

def calculate(args):
    if not isinstance(args, dict) or set(args) != {'op','a','b'}:
        raise ValueError('INVALID_CALC_ARGS')
    def number(x):
        if type(x) not in (str,int,float) or len(str(x)) > 64:
            raise ValueError('INVALID_NUMBER')
        try: n = Decimal(str(x))
        except InvalidOperation: raise ValueError('INVALID_NUMBER') from None
        if not n.is_finite() or abs(n)>Decimal('1e15') or n.as_tuple().exponent < -18:
            raise ValueError('INVALID_NUMBER')
        return n
    a,b=number(args['a']),number(args['b'])
    op=args['op']
    with localcontext() as ctx:
        ctx.prec=40
        if op=='add': r=a+b
        elif op=='subtract': r=a-b
        elif op=='multiply': r=a*b
        elif op=='divide' and b: r=a/b
        elif op=='percent': r=a*b/100
        else: raise ValueError('INVALID_OPERATION')
        return {'result':format(r,'f')}
