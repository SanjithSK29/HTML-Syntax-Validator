"""
html_lexer.py
-------------
Lexical analyzer for simple HTML validation using PLY.
Tokenizes tags, attributes and text for a small HTML subset.
"""

import ply.lex as lex

tokens = (
    'TAG_END_OPEN',   # </
    'TAG_OPEN',       # <
    'TAG_CLOSE',      # >
    'EQUALS',         # =
    'TAG_NAME',       # div, p, h1, etc.
    'ID_ATTR',        # id
    'STRING',         # "value"
    'TEXT'            # text between tags
)

# simple literal/sequence tokens
t_TAG_END_OPEN = r'</'
t_TAG_OPEN = r'<'
t_TAG_CLOSE = r'>'
t_EQUALS = r'='

def t_ID_ATTR(t):
    r'id'
    return t

def t_STRING(t):
    r'"[a-zA-Z0-9_\- ]*"'
    return t

# Tag name: starts with letter, may include digits (e.g., h1)
def t_TAG_NAME(t):
    r'[a-zA-Z][a-zA-Z0-9]*'
    # Ensure this TAG_NAME is actually inside a tag (immediately after '<' or after '</')
    # If it's not, reclassify as TEXT (so "Hello" won't become TAG_NAME)
    if t.lexpos > 0 and t.lexer.lexdata[t.lexpos - 1] not in ['<', '/']:
        t.type = 'TEXT'
    return t

# TEXT: anything that is not a tag symbol, quote, equals or newline
def t_TEXT(t):
    r'[^<>=\n"]+'
    # strip incidental whitespace? keep as-is
    return t

# ignore spaces and tabs
t_ignore = ' \t'

def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)

def t_error(t):
    print(f"Illegal character '{t.value[0]}' at line {t.lineno}")
    t.lexer.skip(1)

# build lexer
lexer = lex.lex()

# quick manual test if run directly
if __name__ == "__main__":
    data = input("Enter HTML to tokenize: ")
    lexer.input(data)
    for tok in lexer:
        print(tok)
