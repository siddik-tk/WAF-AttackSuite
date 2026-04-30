import base64
import urllib.parse
import random
import string


def urlencode(payload: str) -> str:
    return urllib.parse.quote(payload, safe="")


def double_urlencode(payload: str) -> str:
    return urllib.parse.quote(urllib.parse.quote(payload, safe=""), safe="")


def base64_encode(payload: str) -> str:
    return base64.b64encode(payload.encode()).decode()


def unicode_encode(payload: str) -> str:
    return ''.join([f'\\u{ord(c):04x}' for c in payload])


def hex_encode(payload: str) -> str:
    return ''.join([f'%{ord(c):02x}' for c in payload])


def html_entity_encode(payload: str) -> str:
    return ''.join([f'&#{ord(c)};' for c in payload])


def case_randomize(payload: str) -> str:
    return ''.join(
        c.upper() if random.random() > 0.5 else c.lower()
        for c in payload
    )


def comment_inject(payload: str) -> str:
    """Inject SQL/JS inline comments to break keyword matching."""
    keywords = ["SELECT", "UNION", "INSERT", "UPDATE", "DELETE",
                "SCRIPT", "ALERT", "ONERROR", "ONLOAD"]
    result = payload
    for kw in keywords:
        if kw.lower() in payload.lower():
            idx = payload.lower().find(kw.lower())
            original = payload[idx:idx + len(kw)]
            # inject /**/ after first 2 chars
            injected = original[:2] + "/**/" + original[2:]
            result = result.replace(original, injected, 1)
    return result


def string_concat_js(payload: str) -> str:
    """Split payload string into JS string concatenation."""
    if len(payload) < 4:
        return payload
    mid = len(payload) // 2
    return f"'{payload[:mid]}'+'{payload[mid:]}'"


def multi_encode(payload: str) -> str:
    """URL encode then hex encode — double layer."""
    return hex_encode(urllib.parse.quote(payload, safe=""))


OBFUSCATOR = {
    "url":          urlencode,
    "double_url":   double_urlencode,
    "base64":       base64_encode,
    "unicode":      unicode_encode,
    "hex":          hex_encode,
    "html_entity":  html_entity_encode,
    "case_random":  case_randomize,
    "comment":      comment_inject,
    "js_concat":    string_concat_js,
    "multi":        multi_encode,
}
