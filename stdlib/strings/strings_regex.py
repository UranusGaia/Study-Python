import re
import textwrap

# --- str methods ---
s = "  Hello, World!  "
print(s.strip())
print(s.lstrip().rstrip())
print("hello".center(20, "-"))
print("banana".replace("a", "o", 2))   # limit replacements
print("one,two,,three".split(","))
print("one,two,,three".split(",", maxsplit=2))
print("/path/to/file".rsplit("/", 1))

# join
print(", ".join(["alpha", "beta", "gamma"]))

# startswith / endswith with tuple
filename = "report.pdf"
print(filename.endswith((".pdf", ".doc", ".txt")))

# partition / rpartition
print("key=value=extra".partition("="))    # ('key', '=', 'value=extra')
print("key=value=extra".rpartition("="))   # ('key=value', '=', 'extra')

# translate / maketrans
table = str.maketrans("aeiou", "AEIOU", " ")
print("hello world".translate(table))   # vowels upper, spaces removed


# --- re basics ---
pattern = re.compile(r"\b\w{4}\b")   # exactly 4-letter words
text = "The quick brown fox jumps over the lazy dog"
print(pattern.findall(text))

# match vs search vs fullmatch
print(re.match(r"\d+", "42abc").group())      # matches at start
print(re.search(r"\d+", "abc42def").group())  # anywhere
print(re.fullmatch(r"\d+", "42"))             # full string

# Groups
m = re.search(r"(\d{4})-(\d{2})-(\d{2})", "Date: 2024-03-15")
if m:
    print(m.group(0), m.group(1), m.group(2), m.group(3))
    print(m.groups())

# Named groups
m = re.search(r"(?P<year>\d{4})-(?P<month>\d{2})-(?P<day>\d{2})", "2024-03-15")
if m:
    print(m.groupdict())

# Substitution
result = re.sub(r"\b(\w)", lambda m: m.group(1).upper(), "hello world foo")
print(result)

# Split on multiple delimiters
parts = re.split(r"[,;\s]+", "one, two;three  four")
print(parts)

# Flags
print(re.findall(r"python", "Python PYTHON python", re.IGNORECASE))


# --- textwrap ---
long_text = "This is a fairly long sentence that we want to wrap at a certain width for display purposes."
print(textwrap.fill(long_text, width=40))
print(textwrap.shorten(long_text, width=40, placeholder=" ..."))

code = """
    def foo():
        return 42
"""
print(textwrap.dedent(code))
