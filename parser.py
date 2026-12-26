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


def check(token, allowed, operator, needs):
    if token[0] not in allowed:
        raise ParseError(f"Syntax error on line {operator[2]}: '{operator[1]}' "
                         f"needs {needs}, but {describe(token)}")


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
        # delulu comes before its numbers, so handle it before expecting a value
        if token[1] == "delulu":
            operator = self.advance()
            low = self.advance()
            check(low, ("INT", "ID"), operator, "two numbers")
            high = self.advance()
            check(high, ("INT", "ID"), operator, "two numbers")
            return Random(to_node(low), to_node(high))
        if token[0] not in ("INT", "BOOL", "ID"):
            last = self.tokens[self.pos - 1]
            raise ParseError(f"Syntax error on line {last[2]}: expected a value "
                             f"after '{last[1]}', but {describe(token)}")
        self.advance()
        if self.current()[1] == "ate":
            operator = self.advance()
            right = self.advance()
            check(token, ("INT", "ID"), operator, "a number or variable")
            check(right, ("INT", "ID"), operator, "a number or variable")
            return Subtract(to_node(token), to_node(right))
        if self.current()[1] == "larps":
            operator = self.advance()
            right = self.advance()
            # the left side was already checked at the top
            check(right, ("INT", "BOOL", "ID"), operator, "a number, fax, cap or a variable")
            return Equals(to_node(token), to_node(right))
        if self.current()[1] == "messwith":
            operator = self.advance()
            right = self.advance()
            check(token, ("BOOL", "ID"), operator, "fax, cap or a variable")
            check(right, ("BOOL", "ID"), operator, "fax, cap or a variable")
            return And(to_node(token), to_node(right))
        return to_node(token)

    def assignment(self):
        name = self.advance()[1]
        self.expect("is")
        value = self.expression()
        return Assignment(name, value)

    def output(self):
        self.advance()      # skip 'mog'
        value = self.expression()
        return Output(value)

    def statement(self):
        token = self.current()
        if token[1] == "mog":
            node = self.output()
        elif token[0] == "ID":
            node = self.assignment()
        else:
            # an empty file has its EOF on line 0, which would confuse the user
            line = max(token[2], 1)
            raise ParseError(f"Syntax error on line {line}: a statement must start "
                             f"with a variable name or 'mog', but {describe(token)}")
        self.expect("periodt")
        return node

    def program(self):
        statements = [self.statement()]     # the grammar needs at least one
        while self.current()[0] != "EOF":
            statements.append(self.statement())
        return Program(statements)


def parse(tokens):
    return Parser(tokens).program()
