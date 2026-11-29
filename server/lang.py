"""
Language detection from the caller's transcript.
Looks at the Unicode script of the words, so "hello" means English and
Devanagari means Hindi. Noise transcribed as Japanese, Chinese or Tamil
is treated as unsupported, so the bot asks the caller to repeat.
"""

SUPPORTED = {"en", "hi", "te"}


def detect_language(text: str) -> str:
    """Return 'en', 'hi', 'te', 'unsupported', or 'unknown' for a transcript."""
    counts = {"en": 0, "hi": 0, "te": 0, "unsupported": 0}

    for ch in text:
        cp = ord(ch)
        if 0x0900 <= cp <= 0x097F:            # Devanagari (Hindi)
            counts["hi"] += 1
        elif 0x0C00 <= cp <= 0x0C7F:          # Telugu
            counts["te"] += 1
        elif (0x0B80 <= cp <= 0x0BFF          # Tamil
              or 0x3040 <= cp <= 0x30FF       # Japanese kana
              or 0x4E00 <= cp <= 0x9FFF):     # CJK ideographs (Chinese/Japanese)
            counts["unsupported"] += 1
        elif ch.isascii() and ch.isalpha():   # Latin letters
            counts["en"] += 1

    total = sum(counts.values())
    if total == 0:
        return "unknown"

    best = max(counts, key=counts.get)
    # Unsupported scripts win only if they are the majority
    return best if counts[best] > 0 else "unknown"


if __name__ == "__main__":
    tests = ["hello", "नमस्ते", "నమస్కారం", "こんにちは", "நீங்க", "2233445566"]
    for t in tests:
        print(f"{t!r} -> {detect_language(t)}")