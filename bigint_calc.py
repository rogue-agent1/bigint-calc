#!/usr/bin/env python3
"""bigint_calc - Arbitrary precision calculator."""
import sys, argparse, json, operator

OPS = {"+": operator.add, "-": operator.sub, "*": operator.mul, "//": operator.floordiv, "%": operator.mod, "**": operator.pow, "gcd": lambda a,b: a if b==0 else OPS["gcd"](b, a%b), "lcm": lambda a,b: abs(a*b)//OPS["gcd"](a,b) if a and b else 0}

def factorial(n):
    r = 1
    for i in range(2, n+1): r *= i
    return r

def main():
    p = argparse.ArgumentParser(description="Big integer calculator")
    p.add_argument("a", help="First number")
    p.add_argument("op", choices=["+","-","*","//","%","**","gcd","lcm","factorial"])
    p.add_argument("b", nargs="?", help="Second number")
    args = p.parse_args()
    if args.op == "factorial":
        n = int(args.a); r = factorial(n)
        print(json.dumps({"n": n, "factorial": str(r), "digits": len(str(r))}))
    else:
        a, b = int(args.a), int(args.b)
        r = OPS[args.op](a, b)
        print(json.dumps({"a": str(a), "op": args.op, "b": str(b), "result": str(r), "digits": len(str(abs(r)))}))

if __name__ == "__main__": main()
