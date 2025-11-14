"""
main.py
-------
Driver: shows tokens then runs parser.validate_html().
"""

from html_parser import validate_html
from html_lexer import lexer

def main():
    print("=== HTML Syntax Validator (PLY Tool) ===")
    print("Enter your HTML snippet below. Press Ctrl+D (Mac/Linux) or Ctrl+Z + Enter (Windows) when done.\n")

    import sys
    html_input = sys.stdin.read()

    if not html_input.strip():
        print("No input provided.")
        return

    print("\n--- Tokens (Lexical Analysis) ---")
    lexer.input(html_input)
    for tok in lexer:
        print(tok)

    print("\n--- Syntax Validation ---")
    validate_html(html_input)

if __name__ == "__main__":
    main()
