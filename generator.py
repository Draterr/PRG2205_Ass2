import random
from parser import *

def generateVariable(name):
    return name

def generatePrint(statement):
    return f"print({statement})"

def generateSubtract(left,right):
    return f"{left} - {right}"

def generateAssignment(name, value):
    return f"{name} = {value}"

def generateRandomiser(low,high):
    return f"random.randint({low},{high})"

def generateAnd(left,right):
    return f"{left} and {right}"

def generateEquals(left,right):
    return f"{left} == {right}"



def generateExpression(node):
    if isinstance(node, Random):
        low = generateExpression(node.low)
        high = generateExpression(node.high)
        return generateRandomiser(low,high)
    
    elif isinstance(node, Subtract):
        left = generateExpression(node.left)
        right = generateExpression(node.right)
        return generateSubtract(left,right)
    
    elif isinstance(node, And):
        left = generateExpression(node.left)
        right = generateExpression(node.right)
        return generateAnd(left,right)
    
    elif isinstance(node, Equals):
        left = generateExpression(node.left)
        right = generateExpression(node.right)
        return generateEquals(left,right)
    
    elif isinstance(node, Variable):
        return generateVariable(node.name)

    else:
        return str(node)
    
def generateStatement(statement):
    value = generateExpression(statement.value)
    if isinstance(statement, Assignment):
        return generateAssignment(statement.name, value)
    return generatePrint(value)

def generate(program):
    lines = ["import random"]
    for statement in program.statements:
        lines.append(generateStatement(statement))
    return "\n".join(lines)





