#Zlang specifc errors
class ZlangError(Exception):
    pass
class LexicalError(ZlangError):
    pass
class ParseError(ZlangError):
    pass
class ZlangRuntimeError(ZlangError):
    pass
