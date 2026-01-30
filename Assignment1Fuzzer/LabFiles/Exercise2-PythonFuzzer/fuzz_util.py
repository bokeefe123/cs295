from sympy import parse_expr as sympy_parse_expr
from sympy import simplify as sympy_simplify


def bad_input(text):
        if text in [""]:
                return True

        return False

def symbolic_simplify(text):
        if bad_input(text):
                return

        try:
                expr = sympy_parse_expr(text,evaluate=False)
        except SyntaxError as e:
                if "invalid syntax" in str(e):
                        return
                else:
                        raise Exception("unexpected parsing error: <%s>" % e)
        # this is the error that occurs when a divide by zero is present in the text.
        # not clear if this is a reasonable error produce when evaluate is set to false.
        except ZeroDivisionError:
            return


        # Wrap this in a try...except.. block to explore more unwanted behaviors in the 
        # library function
        sympy_simplify(expr)


def consumeValidVariable(fdp, nchars):
    valid_chars = ["a","b","c"]
    varname = ""
    for i in range(nchars):
        varname += fdp.PickValueInList(valid_chars)

    return varname

def _rec(fdp,depth):
        funcs = ["sin","cos","tan","sqrt","exp","ln","log"]
        ops = funcs + ["+","-","*","**","/","paren","number","var"]
        if depth > 0:
                index = fdp.ConsumeIntInRange(0,len(ops)-1)
        else:
                index = fdp.PickValueInList([len(ops)-1,len(ops)-2])

        op = ops[index]
        if op == "+" or op == "-" or op == "*" or op == "/" or op == "**":
                arg0 = _rec(fdp,depth-1)
                arg1 = _rec(fdp,depth-1)
                return "(%s) %s (%s)" % (arg0,op,arg1)

        elif op == "paren":
                arg0 = _rec(fdp,depth-1)
                return "(%s)" % arg0

        elif op in funcs:
            arg0 = _rec(fdp,depth-1)
            return "%s(%s)" % (op,arg0)

        elif op == "number":
            # no nan or inf
            return "%s" % fdp.ConsumeRegularFloat()

        elif op == "var":
            #return "%s" % fdp.ConsumeString(2)
            #  valid variables
            return consumeValidVariable(fdp, 1)


def generateValidAST(input_bytes):
    import atheris
    fdp = atheris.FuzzedDataProvider(input_bytes)
    return _rec(fdp,5)
