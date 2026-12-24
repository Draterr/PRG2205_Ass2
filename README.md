# Zlang

Zlang is a mini programming language that uses Gen Z slang as its syntax. Zlang programs are compiled into Python 3.

## Example

```
rizz isgiving 10 periodt
mog rizz ate 3 periodt
mog rizz larps 10 periodt
mog fax fwith cap periodt
mog delulu 1 to 6 periodt
```

## Keywords

| Zlang | Meaning |
| --- | --- |
| `periodt` | Ends a statement |
| `is` / `isgiving` | Assignment |
| `mog` | Output |
| `ate` | Subtraction |
| `larps` | Equal to |
| `fwith` / `messwith` | Logical AND |
| `fax` / `cap` | True / false |
| `delulu a to b` | Random number between a and b |

## Compiler

Lexer → Parser → Code generator → Python

## Running

```
python zlang.py program.zl
```

## Grammar 

```ebnf
program    = statement, { statement } ;
statement  = ( assignment | output ), "periodt" ;
assignment = identifier, "is", expression ;
output     = "mog", expression ;
expression = number, "ate", number          (* subtraction *)
           | value, "larps", value          (* equal to *)
           | logic, "messwith", logic       (* logical AND *)
           | "delulu", number, number       (* random number *)
           | integer | boolean | identifier ;
value      = integer | boolean | identifier ;
number     = integer | identifier ;
logic      = boolean | identifier ;
boolean    = "fax" | "cap" ;
integer    = digit, { digit } ;
identifier = letter, { letter | digit | "_" } ;
letter     = "a" | ... | "z" | "A" | ... | "Z" ;
digit      = "0" | ... | "9" ;
```
