import re
from error import LexicalError
from keyword import kwlist

#digits token regex
isdigit = r"[0-9]+"
#identifier token regex
isidentifier = r"[A-Za-z][A-Za-z0-9_]*"
boolean = ("fax","cap")
reserved_words = ("periodt","is","mog","ate","larps","messwith","delulu")
python_words = ("print","random","min","max")

#categorise lexeme to its token category
def lexical_analysis(*,line: str,line_number: int) -> list[tuple]:
    res = []
    for lexeme in line.split():
        #check which token the lexeme belongs to
        if lexeme in reserved_words:
            token_type = "KEYWORD"
        elif lexeme in boolean:
            token_type = "BOOL"   
        elif re.fullmatch(isdigit,lexeme):
            token_type = "INT"   
        elif re.fullmatch(isidentifier,lexeme):
            if lexeme in kwlist or lexeme in python_words:
                raise LexicalError(f"Lexical error on line {line_number}: '{lexeme}' cannot be used as a variable name")
            token_type = "ID"   
        else:
            #unrecognized lexeme gets an error
            raise LexicalError(f"Lexical error on line {line_number}: invalid token '{lexeme}'")
        res.append((token_type,lexeme,line_number))
    return res
        

def tokenize(sourcecode: str) -> list:
    lexed = []
    split_source = sourcecode.splitlines()
    try:
        for line_number,line in enumerate(split_source):
            lexed.extend(lexical_analysis(line=line,line_number=line_number+1))
    except LexicalError as error:
        print(error)
    #let the parser know the code ends
    lexed.append(("EOF","",len(split_source)))
    return lexed
