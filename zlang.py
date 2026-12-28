import sys
from lexer import tokenize
from parser import parse
from generator import generate
from error import ZlangError

#check if a file is provided
if len(sys.argv) <= 1:
    print("file not provided")
    sys.exit(1)

filename = sys.argv[1]

with open(filename) as f:
    sourcecode = f.read()

try:
    #Lexical analysis
    tokens = tokenize(sourcecode)
    #Syntax analysis
    parsed = parse(tokens)
    print(parsed)
    #Code generation
    generated_code = generate(parsed)
    print(generated_code)
    exec(generated_code)
except ZlangError as error:
    #stop at the first lexical or syntax error
    print(error)
    sys.exit(1)




