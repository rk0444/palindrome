# Palindrome & Pattern Generator

A Theory of Computation (TOC) project for exploring context-free grammars of the form

```
S → xSy | x'Sy' | ... | base | base' ...
```

where `S` wraps itself in matching outer symbols and stops at a base string.

It comes in two versions with the same features: a Python console program and a single web page.

## Features

1. **Generate** every valid string of a language up to a chosen length (shortest first, capped at 2,000 strings).
2. **Test** whether a string belongs to a language and show its derivation, e.g. `S ⇒ aSa ⇒ abSba ⇒ abcba`. Rejected strings show what was left after peeling matching outer symbols.
3. **Show** the production rules of every language.
4. **Add** your own language of the same shape.
5. **Parse tree** (web version): a drawing of how the grammar builds the tested string.

## Built-in languages

| Language | Grammar |
|---|---|
| { wcwᴿ \| w ∈ {a,b}* } | S → aSa \| bSb \| c |
| { aⁿbⁿ \| n ≥ 0 } | S → aSb \| ε |
| { wwᴿ \| w ∈ {a,b}* } | S → aSa \| bSb \| ε |
| All palindromes over {a,b} | S → aSa \| bSb \| ε \| a \| b |
| { aⁿbⁿ \| n ≥ 1 } | S → aSb \| ab |
| { 0ⁿ1²ⁿ \| n ≥ 0 } | S → 0S11 \| ε |

## Web version

[`docs/index.html`](docs/index.html) is the same tool as a single web page: pick a language, drag a slider to generate strings, and type a string to see its derivation and parse tree. Open the file in any browser, or view it online at https://rk0444.github.io/palindrome/ once GitHub Pages is turned on (Settings → Pages → branch `main`, folder `/docs`).

The page keeps its own JavaScript copy of the grammar logic, so a change to `Language` in the Python file needs the same change there. Add `#test` to the page URL to run its self-test.

## Usage

Requires Python 3.7+ and no other packages.

```
python palindrome_pattern_generator.py          # interactive menu
python palindrome_pattern_generator.py --test   # self-test
```

When testing strings, type `eps` for the empty string and a blank line to go back to the menu.
Ctrl+C exits at any prompt.

Example (option 2, language { wcwᴿ }):

```
String: abcba
  ACCEPTED ✔   Derivation: S ⇒ aSa ⇒ abSba ⇒ abcba
String: abcaa
  REJECTED ✘   After removing matching outer symbols, 'bca' is left, which no rule can produce.
```

### Adding your own language

Option 4 asks for wrap rules as `left,right` pairs and base strings separated by spaces. For example, all palindromes over {a,b}:

```
Wrap rules:   a,a b,b
Base strings: eps a b
```

Custom languages last only while the program (or the web page) is open; they are not saved.

## Project structure

```
palindrome_pattern_generator.py   Python console program and its self-test
docs/index.html                   Web version (served by GitHub Pages)
README.md
LICENSE                           MIT
```

## License

[MIT](LICENSE)
