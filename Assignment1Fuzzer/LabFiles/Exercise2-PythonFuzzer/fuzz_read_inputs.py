import fuzz_util
import os


def report_fuzzer_inputs():
        for root,dirs,files in os.walk(".",topdown=False):
                for filename in files:
                        if not "crash-" in filename and \
                           not "oom-" in filename and \
                           not "slow-unit" in filename:
                                continue

                        filepath = "%s/%s" % (root,filename)
                        with open(filepath, "rb") as fh:
                            print("file: %s" % filepath)
                            bytestr = fh.read()
                            print("bytes: <%s>" % bytestr)
                            text = fuzz_util.generateValidAST(bytestr)
                            print("expr: <%s>" % text)
                            print("\n")
                            fuzz_util.symbolic_simplify(text)
#run_fuzzer()
report_fuzzer_inputs()
