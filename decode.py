import string
from base64 import b64decode

# --- Reverse of encryptme.py functions ---

def step1(s: str) -> str:
    src = "zyxwvutsrqponZYXWVUTSRQPONmlkjihgfedcbaMLKJIHGFEDCBA"
    dst = "mlkjihgfedcbaMLKJIHGFEDCBAzyxwvutsrqponZYXWVUTSRQPON"
    table = str.maketrans(src, dst)
    return s.translate(table)

def decode_step2(s: str) -> str:
    return b64decode(s.encode()).decode()

def decode_step3(s: str, shift=4) -> str:
    # Reverse the Caesar shift of +4, so apply -4
    lower = string.ascii_lowercase
    shifted = lower[-shift:] + lower[:-shift]
    table = str.maketrans(lower, shifted)
    return s.translate(table)

def decrypt(ciphertext: str) -> str:
    s = ciphertext.strip()

    while s and s[0] in "123":
        op = s[0]
        body = s[1:]

        if op == "1":
            s = step1(body)
        elif op == "2":
            s = decode_step2(body)
        elif op == "3":
            s = decode_step3(body)
        else:
            break

    # Final stage: should begin with "2" + base64
    if s.startswith("2"):
        s = b64decode(s[1:].encode()).decode()

    return s


if __name__ == "__main__":
    with open("intercepted.txt", "r") as f:
        cipher = f.read().strip()

    result = decrypt(cipher)
    print("\nDecrypted message:")
    print(result)
