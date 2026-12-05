# Palindrome & Pattern Generator

A Theory of Computation (TOC) project: a console tool for context-free grammars of the form

```
S → xSy | x'Sy' | ... | base | base' ...
```

where `S` wraps itself in matching outer symbols and stops at a base string.

## Features

1. **Generate** every valid string of a language up to a chosen length (shortest first, capped at 2,000 strings).
2. **Test** whether a string belongs to a language and show its derivation, e.g. `S ⇒ aSa ⇒ abSba ⇒ abcba`. Rejected strings show what was left after peeling matching outer symbols.
3. **Show** the production rules of every language.
4. **Add** your own language of the same shape.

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

### Adding your own language

Option 4 asks for wrap rules as `left,right` pairs and base strings separated by spaces. For example, all palindromes over {a,b}:

```
Wrap rules:   a,a b,b
Base strings: eps a b
```

## License

[MIT](LICENSE)
