"""
Palindrome & Pattern Generator  -  Theory of Computation (TOC) project

Every language here is a Context-Free Grammar of the form
    S -> x S y | x S y | ... | base | base ...
i.e. S wraps itself in matching outer symbols, and stops at a base string.

The program can:
  1. Show the grammar (production rules) of a language
  2. Generate all valid strings up to a chosen length
  3. Test whether a string belongs to the language, with its derivation
  4. Let you define your own language of the same shape

Run:        python palindrome_pattern_generator.py
Self-test:  python palindrome_pattern_generator.py --test
"""

import sys


class Language:
    def __init__(self, name, wraps, bases, note=""):
        self.name = name
        self.wraps = wraps      # list of (left, right) pairs: rule S -> left S right
        self.bases = bases      # list of strings: rule S -> base   ("" means epsilon)
        self.note = note
        for left, right in wraps:
            if left + right == "":
                raise ValueError("A rule S -> S would loop forever; each wrap must add a symbol.")

    def grammar(self):
        rules = [f"{l}S{r}" for l, r in self.wraps] + [b if b else "ε" for b in self.bases]
        return "S → " + " | ".join(rules)

    def generate(self, max_len, limit=None):
        """All strings of the language with length <= max_len, shortest first.
        With limit, stops once that many strings are found (the count can grow exponentially)."""
        found = {b for b in self.bases if len(b) <= max_len}
        frontier = list(found)
        while frontier and not (limit and len(found) >= limit):
            nxt = []
            for s in frontier:
                for l, r in self.wraps:
                    t = l + s + r
                    if len(t) <= max_len and t not in found:
                        found.add(t)
                        nxt.append(t)
            frontier = nxt
        return sorted(found, key=lambda s: (len(s), s))

    def derive(self, s):
        """Return the list of rules used to derive s (outermost first), or None if s is not in the language."""
        # Depth-first search over slices s[i:j] with an explicit stack: no recursion limit on long strings,
        # and each slice is visited once, so overlapping wrap rules cannot blow up.
        parent = {(0, len(s)): None}
        stack = [(0, len(s))]
        while stack:
            i, j = stack.pop()
            if s[i:j] in self.bases:
                rules = [("base", s[i:j])]
                while parent[(i, j)]:
                    (i, j), l, r = parent[(i, j)]
                    rules.append(("wrap", l, r))
                return rules[::-1]
            for l, r in reversed(self.wraps):  # reversed so the first rule is tried first
                if j - i >= len(l) + len(r) and s.startswith(l, i) and s.endswith(r, i, j):
                    inner = (i + len(l), j - len(r))
                    if inner not in parent:
                        parent[inner] = ((i, j), l, r)
                        stack.append(inner)
        return None

    def derivation_steps(self, s):
        """Human-readable derivation like:  S ⇒ aSa ⇒ abSba ⇒ abcba"""
        rules = self.derive(s)
        if rules is None:
            return None
        steps, left, right = ["S"], "", ""
        for rule in rules:
            if rule[0] == "wrap":
                left, right = left + rule[1], rule[2] + right
                steps.append(f"{left}S{right}")
            else:
                steps.append(left + rule[1] + right or "ε")
        return " ⇒ ".join(steps)

    def why_rejected(self, s):
        """Peel matching outer layers as far as possible and report what is left over."""
        current = s
        while current not in self.bases:
            for l, r in self.wraps:
                if len(current) >= len(l) + len(r) and current.startswith(l) and current.endswith(r):
                    inner = current[len(l):len(current) - len(r)]
                    if inner != current:
                        current = inner
                        break
            else:
                break
        return current


LANGUAGES = [
    Language("L = { wcwᴿ | w ∈ {a,b}* }", [("a", "a"), ("b", "b")], ["c"],
             "Palindromes with a centre marker c"),
    Language("L = { aⁿbⁿ | n ≥ 0 }", [("a", "b")], [""],
             "Equal a's followed by equal b's"),
    Language("L = { wwᴿ | w ∈ {a,b}* }", [("a", "a"), ("b", "b")], [""],
             "Even-length palindromes"),
    Language("L = { all palindromes over {a,b} }", [("a", "a"), ("b", "b")], ["", "a", "b"],
             "Odd and even palindromes"),
    Language("L = { aⁿbⁿ | n ≥ 1 }", [("a", "b")], ["ab"],
             "Like aⁿbⁿ but the empty string is not allowed"),
    Language("L = { 0ⁿ1²ⁿ | n ≥ 0 }", [("0", "11")], [""],
             "Every 0 is matched by two 1's"),
]


# ---------------------------------------------------------------- console UI

GENERATE_LIMIT = 2000  # option 1 stops here; palindromes double every 2 characters


def line():
    print("-" * 60)


def pick_language():
    line()
    print("Choose a language:")
    for i, lang in enumerate(LANGUAGES, 1):
        print(f"  {i}. {lang.name:<38} {lang.note}")
    choice = input("Language number: ").strip()
    if choice.isdecimal() and 1 <= int(choice) <= len(LANGUAGES):
        return LANGUAGES[int(choice) - 1]
    print("Invalid choice.")
    return None


def show_generate(lang):
    n = input("Generate strings up to length: ").strip()
    if not n.isdecimal():
        print("Please enter a whole number.")
        return
    strings = lang.generate(int(n), limit=GENERATE_LIMIT)
    print(f"\n{lang.name}\nGrammar: {lang.grammar()}\n")
    if len(strings) >= GENERATE_LIMIT:
        strings = strings[:GENERATE_LIMIT]
        print(f"Too many strings: showing the first {GENERATE_LIMIT}. Choose a smaller length for the full list.")
    else:
        print(f"{len(strings)} string(s) of length ≤ {n}:")
    for s in strings:
        print(f"  {s if s else 'ε':<20} (length {len(s)})")


def show_test(lang):
    print(f"\n{lang.name}\nGrammar: {lang.grammar()}")
    print("Enter strings to test (type 'eps' for the empty string, blank line to stop).")
    while True:
        s = input("String: ").strip()
        if s == "":
            break
        if s.lower() == "eps":
            s = ""
        steps = lang.derivation_steps(s)
        if steps:
            print(f"  ACCEPTED ✔   Derivation: {steps}")
        else:
            left = lang.why_rejected(s)
            print(f"  REJECTED ✘   After removing matching outer symbols, "
                  f"'{left or 'ε'}' is left, which no rule can produce.")


def add_custom():
    print("\nDefine S → xSy | ... | base | ...")
    print("Wrap rules as left,right pairs separated by spaces. Example for palindromes:  a,a b,b")
    wraps_in = input("Wrap rules: ").split()
    print("Base strings separated by spaces (use 'eps' for the empty string). Example:  c")
    bases_in = input("Base strings: ").split()
    try:
        wraps = [tuple(w.split(",", 1)) for w in wraps_in]
        if any(len(w) != 2 for w in wraps):
            raise ValueError("Each wrap rule must look like left,right")
        bases = ["" if b.lower() == "eps" else b for b in bases_in]
        if not bases:
            raise ValueError("At least one base string is needed, or the grammar never finishes.")
        lang = Language("Custom language", wraps, bases, "User-defined")  # validate before asking for a name
        lang.name = input("Name for this language: ").strip() or lang.name
        LANGUAGES.append(lang)
        print(f"Added. Grammar: {LANGUAGES[-1].grammar()}")
    except ValueError as e:
        print(f"Could not add language: {e}")


def main():
    print("=" * 60)
    print("   PALINDROME & PATTERN GENERATOR  (Context-Free Grammars)")
    print("=" * 60)
    while True:
        line()
        print("1. Generate valid strings up to a length")
        print("2. Test if strings belong to a language")
        print("3. Show grammars of all languages")
        print("4. Add your own language")
        print("5. Exit")
        choice = input("Choice: ").strip()
        if choice == "1":
            lang = pick_language()
            if lang:
                show_generate(lang)
        elif choice == "2":
            lang = pick_language()
            if lang:
                show_test(lang)
        elif choice == "3":
            for lang in LANGUAGES:
                print(f"  {lang.name:<38} {lang.grammar()}")
        elif choice == "4":
            add_custom()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Please choose 1-5.")


# ---------------------------------------------------------------- self-test

def self_test():
    wcw, anbn, wwr, pal, anbn1, zero_ones = LANGUAGES[:6]
    assert wcw.generate(5) == ["c", "aca", "bcb", "aacaa", "abcba", "bacab", "bbcbb"]
    assert anbn.generate(6) == ["", "ab", "aabb", "aaabbb"]
    assert anbn1.generate(4) == ["ab", "aabb"]
    assert zero_ones.generate(6) == ["", "011", "001111"]
    assert wcw.derivation_steps("abcba") == "S ⇒ aSa ⇒ abSba ⇒ abcba"
    assert anbn.derivation_steps("") == "S ⇒ ε"
    assert anbn.derive("aabb") and not anbn.derive("abab") and not anbn.derive("aab")
    assert wwr.derive("abba") and not wwr.derive("aba")
    assert pal.derive("aba") and pal.derive("") and not pal.derive("ab")
    assert not wcw.derive("abba") and wcw.why_rejected("abcaa") == "bca"
    # every generated string must be accepted, and brute force must agree with the generator
    from itertools import product
    for lang in LANGUAGES[:6]:
        alphabet = sorted(set("".join(l + r for l, r in lang.wraps) + "".join(lang.bases)))
        brute = {"".join(p) for n in range(7) for p in product(alphabet, repeat=n) if lang.derive("".join(p))}
        assert brute == set(lang.generate(6)), lang.name
    # long strings must not hit Python's recursion limit
    assert wcw.derive("a" * 3000 + "c" + "a" * 3000)
    assert not wcw.derive("a" * 3000 + "c" + "a" * 2999 + "b")
    # overlapping wrap rules: each slice is visited once, so this stays fast
    overlap = Language("overlap", [("a", "a"), ("aa", "aa"), ("aaa", "aaa")], ["b"])
    assert overlap.derive("a" * 200 + "b" + "a" * 200) and not overlap.derive("a" * 200 + "b" + "a" * 199)
    # the limit stops exponential generation
    assert 2000 <= len(pal.generate(60, limit=2000)) < 10000
    print("All self-tests passed.")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")  # Windows consoles otherwise crash on ⇒, ⁿ, ✔
    if "--test" in sys.argv:
        self_test()
    else:
        try:
            main()
        except (EOFError, KeyboardInterrupt):  # Ctrl+C / Ctrl+Z / Ctrl+D
            print("\nGoodbye!")
