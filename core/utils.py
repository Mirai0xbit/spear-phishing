# core/utils.py
import re, time, functools

def slugify(text: str) -> str:
    """Safe identifier for filenames / URLs."""
    return re.sub(r"[^\w.-]+", "_", text).strip("_") or "user"

def timer(func):
    @functools.wraps(func)
    def wrapper(*a, **kw):
        t0 = time.time()
        r = func(*a, **kw)
        print(f"[timer] {func.__name__} took {(time.time()-t0)*1000:.1f} ms")
        return r
    return wrapper

def is_bot(ua: str, blocked: list) -> bool:
    if not ua:
        return True
    low = ua.lower()
    return any(b.lower() in low for b in blocked)
