from dataclasses import dataclass

from error import ParseError


# A value is an int, a bool (fax / cap) or a Variable.
@dataclass
class Variable:
    name: str

@dataclass
class Subtract:     # number ate number
    left: object
    right: object

@dataclass
class Equals:       # value larps value
    left: object
    right: object

@dataclass
class And:          # logic messwith logic
    left: object
    right: object

@dataclass
class Random:       # delulu number number
    low: object
    high: object

@dataclass
class Assignment:   # identifier is expression
    name: str
    value: object

@dataclass
class Output:       # mog expression
    value: object

@dataclass
class Program:
    statements: list


def describe(token):
    if token[0] == "EOF":
        return "reached the end of the program"
    return f"found '{token[1]}'"


def to_node(token):
    if token[0] == "INT":
        return int(token[1])
    if token[0] == "BOOL":
        return token[1] == "fax"
    return Variable(token[1])


class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0        # index of the token we are looking at

    def current(self):
        return self.tokens[self.pos]

    def advance(self):
        token = self.current()
        self.pos += 1
        return token

    def expect(self, word):
        if self.current()[1] != word:
            # blame the line before the gap, not the next statement's line
            last = self.tokens[self.pos - 1]
            raise ParseError(f"Syntax error on line {last[2]}: expected '{word}' "
                             f"after '{last[1]}', but {describe(self.current())}")
        return self.advance()

    def expression(self):
        token = self.current()
        if token[0] not in ("INT", "BOOL", "ID"):
            last = self.tokens[self.pos - 1]
            raise ParseError(f"Syntax error on line {last[2]}: expected a value "
                             f"after '{last[1]}', but {describe(token)}")
        self.advance()
        return to_node(token)
