from dataclasses import dataclass
from typing import ClassVar


@dataclass(frozen=True)
class Token:
    kind: str
    value: str
    position: int


@dataclass(frozen=True)
class Node:
    op: str
    left: object
    right: object | None = None


def tokenize(source: str) -> list[Token]:
    tokens, i = [], 0
    while i < len(source):
        if source[i].isspace():
            i += 1
        elif source[i].isdigit():
            start = i
            while i < len(source) and source[i].isdigit():
                i += 1
            tokens.append(Token("number", source[start:i], start))
        elif source[i] in "+-*()":
            tokens.append(Token(source[i], source[i], i))
            i += 1
        else:
            raise SyntaxError(f"unexpected character at {i}")
    tokens.append(Token("eof", "", len(source)))
    return tokens


class Parser:
    _binding: ClassVar[dict[str, int]] = {"+": 10, "-": 10, "*": 20}

    def __init__(self, source: str):
        self.tokens = tokenize(source)
        self.index = 0

    @property
    def current(self):
        return self.tokens[self.index]

    def take(self):
        token = self.current
        self.index += 1
        return token

    def expression(self, minimum=0):
        token = self.take()
        if token.kind == "number":
            left = Node("number", int(token.value))
        elif token.kind == "-":
            left = Node("neg", self.expression(30))
        elif token.kind == "(":
            left = self.expression()
            if self.current.kind != ")":
                raise SyntaxError(f"expected ')' at {self.current.position}")
            self.take()
        else:
            raise SyntaxError(f"expected expression at {token.position}")
        while self.current.kind in self._binding and self._binding[self.current.kind] >= minimum:
            op = self.take().kind
            right = self.expression(self._binding[op] + 1)
            left = Node(op, left, right)
        return left

    def parse(self):
        tree = self.expression()
        if self.current.kind != "eof":
            raise SyntaxError(f"unexpected token at {self.current.position}")
        return tree


def evaluate(node: Node) -> int:
    if node.op == "number":
        return node.left
    if node.op == "neg":
        return -evaluate(node.left)
    a, b = evaluate(node.left), evaluate(node.right)
    return a + b if node.op == "+" else a - b if node.op == "-" else a * b


def parse_and_evaluate(source: str) -> int:
    return evaluate(Parser(source).parse())
