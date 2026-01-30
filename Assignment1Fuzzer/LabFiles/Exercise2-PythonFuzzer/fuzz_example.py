import atheris

import atheris
import sys

with atheris.instrument_imports():
        import fuzz_util


def TestOneInput(data):
        ast_text = fuzz_util.generateValidAST(data)
        fuzz_util.symbolic_simplify(ast_text);

def run_fuzzer():
        atheris.Setup(sys.argv, TestOneInput)
        atheris.Fuzz()

run_fuzzer()
