import re
from error import LexicalError

#digits token regex
isdigit = r"[0-9]+"
#identifier token regex
isidentifier = r"[a-zA-z][a-zA-z0-9_]*"
boolean = ("fax","cap")
reserved_words = ("periodt","is","mog","ate","larps","messwith","delulu")

#categorise lexeme to its token category
def lexical_analysis(*,line: str,line_number: int) -> list[tuple]:
    res = []
    for lexeme in line.split():
        token_type = ""
        #check which token the lexeme belongs to
        if lexeme in reserved_words:
            token_type = "KEYWORD"
        elif lexeme in boolean:
            token_type = "BOOL"   
        elif re.fullmatch(isdigit,lexeme):
            token_type = "INT"   
        elif re.fullmatch(isidentifier,lexeme):
            token_type = "ID"   
        else:
            #unrecognized lexeme gets an error
            raise LexicalError(f"Invalid token or unexpected token at {lexeme} on {line_number}")
        res.append((token_type,lexeme,line_number))
    return res
        

