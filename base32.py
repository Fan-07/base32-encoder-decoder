import base64
import re


def encode(text):
    return base64.b32encode(text.encode('utf-8')).decode('utf-8')


def decode(text):
    try:
        padding = (8 - len(text) % 8) % 8
        text = text.upper() + '=' * padding
        return base64.b32decode(text).decode('utf-8')
    except Exception:
        return "[error: invalid base32 string]"


def is_base32(text):
    text = text.strip().upper()
    text_no_pad = text.rstrip('=')
    return bool(re.fullmatch(r'[A-Z2-7]+', text_no_pad)) and len(text) % 8 == 0


def main():
    print("=" * 40)
    print("          Base32 Tool")
    print("  encode: text  →  base32 string")
    print("  decode: base32 string  →  text")
    print("  alphabet: A–Z and 2–7 only")
    print("=" * 40)
    print()

    text = input("Enter text or base32 string: ").strip()

    if is_base32(text):
        output = decode(text)
        print()
        print(f"  Input  : {text}")
        print(f"  Decoded: {output}")
    else:
        output = encode(text)
        print()
        print(f"  Input  : {text}")
        print(f"  Encoded: {output}")

    ratio = round(len(output) / len(text), 2) if text else 0
    print(f"  Ratio  : {len(text)} chars → {len(output)} chars ({ratio}x)")
    print()


if __name__ == "__main__":
    main()
