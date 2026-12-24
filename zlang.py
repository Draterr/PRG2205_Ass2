import sys
from error import LexicalError,ParseError,ZlangRuntimeError
from lexer import lexical_analysis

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
lexed = []
split_source = sourcecode.splitlines()
try:
    for line_number,line in enumerate(split_source):
        lexed.extend(lexical_analysis(line=line,line_number=line_number+1))
except LexicalError as error:
    print(error)
    sys.exit(1)
#let the parser know the code ends
lexed.append(("EOF","",len(split_source)))
