# PEP 570: parameters before / are positional-only
# Parameters after * are keyword-only

def power(base, exp, /):
    """base and exp must be passed positionally."""
    return base ** exp

print(power(2, 10))
# power(base=2, exp=10)  # TypeError


def http_get(url, /, *, timeout=30, retries=3):
    """url: positional-only. timeout, retries: keyword-only."""
    return f"GET {url} timeout={timeout} retries={retries}"

print(http_get("https://example.com", timeout=5))
# http_get(url="https://example.com")  # TypeError — url is positional-only
# http_get("https://example.com", 5)   # TypeError — timeout is keyword-only


def mixed(pos_only, /, normal, *, kw_only):
    """
    pos_only  : positional-only  (before /)
    normal    : positional OR keyword
    kw_only   : keyword-only     (after *)
    """
    return pos_only, normal, kw_only

print(mixed(1, 2, kw_only=3))
print(mixed(1, normal=2, kw_only=3))


# Why positional-only?
# 1. Allows renaming parameters without breaking callers
# 2. Matches built-in function semantics (e.g. len(obj) not len(obj=obj))
# 3. Slight performance gain (no keyword argument processing)

# Built-ins like len, abs, int already behave this way
# int(x=3)  # works (int has /? actually no for some)
# len(obj=[1,2])  # TypeError: len() takes no keyword arguments

def clamp(x: float, lo: float = 0.0, hi: float = 1.0, /) -> float:
    return max(lo, min(hi, x))

print([clamp(v) for v in [-0.5, 0.3, 1.5]])
