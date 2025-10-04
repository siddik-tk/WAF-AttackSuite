import base64,urllib.parse

payload = "alert"

def urlencode(payload):
    encoded = urllib.parse.quote(payload,safe="")
    return encoded

def base64_encode(payload):
    encoded = base64.b64encode(payload.encode()).decode()
    return encoded

def unicode_encode(payload):
    unicode = ''.join([f'\\u{ord(c):04x}' for c in payload])
    return unicode

OBFUSCATOR ={
    "url": urlencode,
    "unicode": unicode_encode,
    "base64": base64_encode
}

# to check the code is working or not
print(OBFUSCATOR["unicode"](payload))