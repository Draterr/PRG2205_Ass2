import os
import sys
import unittest

# parser.py lives one folder up from this file
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from error import ParseError
from lexer import lexical_analysis
from parser import (And, Assignment, Equals, Output, Parser, Program, Random,
                    Subtract, Variable, parse)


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


class TestSubtract(unittest.TestCase):
    def test_numbers_and_variables(self):
        self.assertEqual(parse_expression("mog x ate 3"),
                         Subtract(Variable("x"), 3))

    def test_wrong_operands(self):
        expected = "Syntax error on line 1: 'ate' needs a number or variable, but "
        cases = {"mog fax ate 2 periodt": "found 'fax'",
                 "mog 2 ate cap periodt": "found 'cap'",
                 "mog 2 ate": "reached the end of the program"}
        for source, ending in cases.items():
            with self.assertRaises(ParseError) as caught:
                parse_expression(source)
            self.assertEqual(str(caught.exception), expected + ending)


class TestEquals(unittest.TestCase):
    def test_any_value_on_both_sides(self):
        self.assertEqual(parse_expression("mog fax larps 1"), Equals(True, 1))
        self.assertEqual(parse_expression("mog x larps cap"),
                         Equals(Variable("x"), False))

    def test_missing_right_side(self):
        with self.assertRaises(ParseError) as caught:
            parse_expression("mog x larps periodt")
        self.assertEqual(str(caught.exception),
                         "Syntax error on line 1: 'larps' needs a number, fax, cap or "
                         "a variable, but found 'periodt'")


class TestAnd(unittest.TestCase):
    def test_booleans_and_variables(self):
        self.assertEqual(parse_expression("mog fax messwith x"),
                         And(True, Variable("x")))

    def test_numbers_are_rejected(self):
        for source in ("mog 5 messwith cap", "mog cap messwith 5"):
            with self.assertRaises(ParseError) as caught:
                parse_expression(source)
            self.assertEqual(str(caught.exception),
                             "Syntax error on line 1: 'messwith' needs fax, cap or "
                             "a variable, but found '5'")


class TestRandom(unittest.TestCase):
    def test_two_numbers(self):
        self.assertEqual(parse_expression("mog delulu 1 x"),
                         Random(1, Variable("x")))

    def test_needs_two_numbers(self):
        expected = "Syntax error on line 1: 'delulu' needs two numbers, but "
        cases = {"mog delulu 1 periodt": "found 'periodt'",
                 "mog delulu fax 7": "found 'fax'",
                 "mog delulu": "reached the end of the program"}
        for source, ending in cases.items():
            with self.assertRaises(ParseError) as caught:
                parse_expression(source)
            self.assertEqual(str(caught.exception), expected + ending)


class TestAssignment(unittest.TestCase):
    def test_assignment(self):
        parser = Parser(lex("x is delulu 1 7 periodt"))
        self.assertEqual(parser.assignment(), Assignment("x", Random(1, 7)))
        self.assertEqual(parser.current()[1], "periodt")


class TestOutput(unittest.TestCase):
    def test_output(self):
        parser = Parser(lex("mog x ate 3 periodt"))
        self.assertEqual(parser.output(), Output(Subtract(Variable("x"), 3)))
        self.assertEqual(parser.current()[1], "periodt")


class TestProgram(unittest.TestCase):
    def test_several_statements(self):
        self.assertEqual(parse(lex("x is 10 periodt\nmog x periodt")),
                         Program([Assignment("x", 10), Output(Variable("x"))]))

    def test_sample_file(self):
        path = os.path.join(os.path.dirname(__file__), "..", "testfiles", "test.zlang")
        with open(path) as f:
            self.assertEqual(len(parse(lex(f.read())).statements), 6)

    def test_error_messages(self):
        start = "a statement must start with a variable name or 'mog', but "
        cases = {
            "x is periodt": "expected a value after 'is', but found 'periodt'",
            "x 10 periodt": "expected 'is' after 'x', but found '10'",
            "mog 5": "expected 'periodt' after '5', but reached the end of the program",
            "5 is x periodt": start + "found '5'",
            "mog delulu 1 periodt": "'delulu' needs two numbers, but found 'periodt'",
            "mog fax ate 2 periodt": "'ate' needs a number or variable, but found 'fax'",
            "mog 5 messwith cap periodt":
                "'messwith' needs fax, cap or a variable, but found '5'",
            "": start + "reached the end of the program",
        }
        for source, message in cases.items():
            with self.assertRaises(ParseError) as caught:
                parse(lex(source))
            self.assertEqual(str(caught.exception),
                             "Syntax error on line 1: " + message)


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
