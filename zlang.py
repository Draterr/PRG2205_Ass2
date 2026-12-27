import sys
from lexer import tokenize
from parser import parse

#check if a file is provided
if len(sys.argv) <= 1:
    print("file not provided")
    sys.exit(1)

filename = sys.argv[1]

with open(filename) as f:
    sourcecode = f.read()

#Lexical analysis
tokens = tokenize(sourcecode)
#Syntax analysis
parsed = parse(tokens)
print(parsed)
