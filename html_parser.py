"""
html_parser.py
--------------
Parser for simple HTML syntax validation using PLY.
This version pushes on open_tag and checks/pops on close_tag so mismatches
are detected immediately (no leftover ambiguous stack messages).
"""

import ply.yacc as yacc
from html_lexer import tokens

# Stack to track open tags
tag_stack = []

# ----------------------------
# Grammar
# ----------------------------

def p_document(p):
    'document : elements'
    # If parse completes and stack is empty -> valid
    if not tag_stack:
        print("✅ Valid HTML syntax (for supported subset).")

def p_elements_multiple(p):
    'elements : element elements'
    pass

def p_elements_empty(p):
    'elements :'
    pass

# element uses open_tag content close_tag
def p_element(p):
    'element : open_tag content close_tag'
    # nothing to do here — open_tag pushed, close_tag validated & popped

# open_tag: push tag name onto stack
def p_open_tag(p):
    'open_tag : TAG_OPEN TAG_NAME opt_attr TAG_CLOSE'
    tagname = p[2]
    # push the tag that just opened
    tag_stack.append(tagname)
    # we don't return anything, just track

# close_tag: pop only if it matches the top; otherwise raise error
def p_close_tag(p):
    'close_tag : TAG_END_OPEN TAG_NAME TAG_CLOSE'
    closename = p[2]
    if not tag_stack:
        # trying to close when nothing open
        raise SyntaxError(f"❌ Closing tag </{closename}> found with no matching opening tag")
    top = tag_stack[-1]
    if top != closename:
        # mismatch: top-of-stack is something else
        raise SyntaxError(f"❌ Tag mismatch: expected </{top}> but found </{closename}>")
    # proper match -> pop
    tag_stack.pop()

# optional attribute rule (id="...") — allowed but ignored in nesting logic
def p_opt_attr(p):
    '''opt_attr : ID_ATTR EQUALS STRING
                |'''
    pass

# content can be text, nested elements, or empty
def p_content_text(p):
    'content : TEXT'
    pass

def p_content_elements(p):
    'content : elements'
    pass

def p_error(p):
    if p:
        # a syntax error in tokens (unexpected token)
        raise SyntaxError(f"❌ Syntax error near '{p.value}' (type={p.type})")
    else:
        raise SyntaxError("❌ Syntax error: unexpected end of input or incomplete structure.")

# ----------------------------
# Build parser
# ----------------------------
parser = yacc.yacc()

def validate_html(html_data):
    """Public API for main.py to validate a given HTML string."""
    tag_stack.clear()
    try:
        parser.parse(html_data)
        if tag_stack:
            print(f"❌ Unclosed tag(s): {tag_stack}")
    except SyntaxError as e:
        print(e)
        
if __name__ == "__main__":
    while True:
        html = input("\nEnter HTML to validate (or 'q' to quit): ")
        if html.lower() == "q":
            break
        validate_html(html)

