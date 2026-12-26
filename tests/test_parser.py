import os
import sys
import unittest

# parser.py lives one folder up from this file
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from error import ParseError
from lexer import lexical_analysis
from parser import Assignment, Parser, Program, Variable


def lex(source):
    # same steps as zlang.py
    lines = source.splitlines()
    tokens = []
    for number, line in enumerate(lines, start=1):
        tokens.extend(lexical_analysis(line=line, line_number=number))
    tokens.append(("EOF", "", len(lines)))
    return tokens


def parse_expression(source):
    parser = Parser(lex(source))
    parser.advance()    # skip 'mog' so we start at the expression
    return parser.expression()


class TestPlainValues(unittest.TestCase):
    def test_integer_boolean_identifier(self):
        self.assertEqual(parse_expression("mog 10"), 10)
        self.assertIs(parse_expression("mog fax"), True)
        self.assertIs(parse_expression("mog cap"), False)
        self.assertEqual(parse_expression("mog rizz"), Variable("rizz"))

    def test_missing_value(self):
        parser = Parser(lex("x is periodt"))
        parser.advance()
        parser.advance()
        with self.assertRaises(ParseError) as caught:
            parser.expression()
        self.assertEqual(str(caught.exception),
                         "Syntax error on line 1: expected a value after 'is', but found 'periodt'")


class TestHelpers(unittest.TestCase):
    def test_expect_moves_forward_on_match(self):
        parser = Parser(lex("x is 10 periodt"))
        parser.advance()
        parser.expect("is")
        self.assertEqual(parser.current()[1], "10")

    def test_expect_reports_wrong_token(self):
        parser = Parser(lex("x 10 periodt"))
        parser.advance()
        with self.assertRaises(ParseError) as caught:
            parser.expect("is")
        self.assertEqual(str(caught.exception),
                         "Syntax error on line 1: expected 'is' after 'x', but found '10'")

    def test_expect_reports_line_before_the_gap(self):
        parser = Parser(lex("mog 5\nmog 6 periodt"))
        parser.advance()
        parser.advance()
        with self.assertRaises(ParseError) as caught:
            parser.expect("periodt")
        self.assertIn("line 1:", str(caught.exception))


class TestNodes(unittest.TestCase):
    def test_same_fields_means_equal(self):
        # later tests compare whole trees, so this has to hold
        self.assertEqual(Program([Assignment("x", 10)]),
                         Program([Assignment("x", 10)]))


if __name__ == "__main__":
    unittest.main()
