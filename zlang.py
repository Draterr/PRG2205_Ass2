import sys
from error import LexicalError,ParseError,ZlangRuntimeError
from lexer import lexical_analysis,tokenize
from parser import parse

#check if a file is provided
if len(sys.argv) <= 1:
    print("file not provided")
    sys.exit(1)

filename = sys.argv[1]

with open(filename) as f:
    sourcecode = f.read()

"""
Lexical Analysis Phase
"""

tokens = tokenize(sourcecode)
parsed = parse(tokens)
print(parsed)
