# HTML Syntax Validator

A simple HTML syntax validator built using PLY (Python Lex-Yacc) that validates HTML structure, particularly focusing on proper tag matching and nesting.

## Overview

This project implements a lexical analyzer and parser for a subset of HTML syntax. It validates:
- Proper opening and closing tag matching
- Correct tag nesting
- Basic attribute syntax (id attributes)
- Text content between tags

## Features

- **Lexical Analysis**: Tokenizes HTML input into tags, attributes, text, and symbols
- **Syntax Validation**: Validates HTML structure and tag matching
- **Tag Stack Tracking**: Ensures all opening tags have matching closing tags
- **Error Reporting**: Provides clear error messages for syntax issues and tag mismatches
- **Interactive Mode**: Can run in interactive mode for testing individual HTML snippets

## Requirements

- Python 3.x
- PLY (Python Lex-Yacc) library

## Installation

1. Install PLY using pip:
```bash
pip install ply
```

2. Clone or download this repository

## Project Structure

```
PES1UG24AM250/
├── html_lexer.py      # Lexical analyzer (tokenizer)
├── html_parser.py     # Syntax parser and validator
├── main.py            # Main driver program
├── parsetab.py        # Auto-generated parser table (created by PLY)
└── parser.out         # Auto-generated parser output (created by PLY)
```

## Usage

### Method 1: Using main.py (Recommended)

Run the main program which shows both tokenization and validation:

```bash
python main.py
```

Then paste your HTML input. Press `Ctrl+D` (Mac/Linux) or `Ctrl+Z + Enter` (Windows) when done.

Example input:
```html
<div id="container"><p>Hello World</p></div>
```

### Method 2: Interactive Mode

Run the parser directly for interactive validation:

```bash
python html_parser.py
```

Enter HTML snippets one at a time. Type 'q' to quit.

### Method 3: Using the Lexer Directly

Test tokenization only:

```bash
python html_lexer.py
```

## Supported HTML Syntax

The validator supports a subset of HTML:

- **Tags**: Any alphanumeric tag names (e.g., `div`, `p`, `h1`, `span`)
- **Attributes**: `id="value"` attributes (other attributes are not currently supported)
- **Text Content**: Text between tags
- **Nested Elements**: Properly nested HTML elements

### Example Valid HTML

```html
<div id="main"><p>Hello</p></div>
```

```html
<h1>Title</h1><p>Paragraph with <span>nested</span> content</p>
```

### Example Invalid HTML

```html
<div><p>Unclosed div</p>
<!-- Missing closing </div> -->
```

```html
<div><p>Mismatched tags</div></p>
<!-- Closing tags don't match opening tags -->
```

## How It Works

1. **Lexical Analysis** (`html_lexer.py`):
   - Tokenizes input into: `TAG_OPEN`, `TAG_CLOSE`, `TAG_NAME`, `TAG_END_OPEN`, `ID_ATTR`, `STRING`, `TEXT`, etc.
   - Handles whitespace and newlines appropriately

2. **Syntax Parsing** (`html_parser.py`):
   - Uses a stack-based approach to track opening tags
   - When an opening tag is encountered, it's pushed onto the stack
   - When a closing tag is encountered, it's validated against the top of the stack
   - Mismatches or unclosed tags are reported as errors

3. **Validation**:
   - Completes successfully only if all tags are properly matched
   - Reports errors for mismatched tags, unclosed tags, or syntax errors

## Output

The program provides two types of output:

1. **Token List**: Shows all tokens identified during lexical analysis
2. **Validation Result**: 
   - ✅ Success message if HTML is valid
   - ❌ Error messages indicating the specific issue

## Limitations

- Only supports `id` attributes (other attributes are not recognized)
- Does not validate HTML semantics (e.g., whether tags are valid HTML5 tags)
- Does not handle self-closing tags (e.g., `<br/>`, `<img/>`)
- Does not handle comments (`<!-- -->`)
- Does not handle DOCTYPE declarations
- Whitespace handling is basic

## Error Messages

The validator provides clear error messages:

- `❌ Tag mismatch: expected </tag1> but found </tag2>` - Closing tag doesn't match opening tag
- `❌ Closing tag </tag> found with no matching opening tag` - Extra closing tag
- `❌ Unclosed tag(s): ['tag']` - Missing closing tag(s)
- `❌ Syntax error near 'token'` - General syntax error

## Development

The parser uses PLY's LALR(1) parsing algorithm. The grammar is defined in `html_parser.py` using PLY's grammar rules.

To regenerate parser tables (if needed):
- Delete `parsetab.py` and `parser.out`
- Run the parser again - PLY will regenerate them automatically

## License

This project appears to be an educational/academic project (based on the directory name format).

## Author

PES1UG24AM250

