# WAF-AttackSuite
**Payload Obfuscation & WAF Bypass Testing Framework**

A Python-based offensive security tool for testing how Web Application Firewalls handle obfuscated payloads. It injects payloads across XSS, SQLi, and LFI categories using multiple encoding techniques, then analyzes responses to detect whether the WAF blocked, passed, or potentially allowed injection.

Built for use on systems you have **explicit permission to test**.

---

## What It Does

For each payload in a chosen category, WAF-AttackSuite:
1. Sends a baseline request with a benign value to capture normal response behavior
2. Applies the chosen obfuscation to each payload
3. Injects the obfuscated payload and captures the response
4. Analyzes the response against the baseline — status code change, response length diff, similarity ratio, and timing — to detect WAF blocks and potential bypass

---

## Obfuscation Methods

| Method        | Description                                      |
|---------------|--------------------------------------------------|
| `url`         | Standard URL encoding (`%3C`, `%3E` …)           |
| `double_url`  | Double URL encoding (`%253C` …)                  |
| `base64`      | Base64 encoding                                  |
| `unicode`     | Unicode escape sequences (`\u003c` …)            |
| `hex`         | Hex percent encoding (`%3c%73` …)                |
| `html_entity` | HTML entity encoding (`&#60;` …)                 |
| `case_random` | Random case mutation (`<ScRiPt>`)                |
| `comment`     | Inline comment injection (`UN/**/ION`)           |
| `js_concat`   | JS string concatenation split (`'ale'+'rt(1)'`)  |
| `multi`       | Double-layer: URL encode → hex encode            |

---

## Payload Categories

- **XSS** — `payloads/xss.json` — script tags, event handlers, SVG, broken tag bypass, unicode in JS
- **SQLi** — `payloads/sqli.json` — boolean-based, UNION, time-based (SLEEP), comment-split, case-mix
- **LFI** — `payloads/lfi.json` — path traversal, double encoding, PHP wrappers, Windows paths

All payloads are JSON with `label`, `value`, and `tags` fields — easy to extend.

---

## Response Analyzer

The analyzer scores each injection result against the baseline:

| Signal                         | Points |
|-------------------------------|--------|
| Status code changed            | +2     |
| Response length diff ≥ 20 chars| +2     |
| Similarity ratio < 0.98        | +1     |
| Response time diff > 1.5s      | +2     |

Score ≥ 3 → marked as `SUSPECTED`.

WAF block detection checks for HTTP 403/406/429/503 and keywords like `blocked`, `forbidden`, `firewall` in the response body.

---

## Installation

```bash
git clone https://github.com/siddik-tk/WAF-AttackSuite.git
cd WAF-AttackSuite
pip install -r requirements.txt
```

---

## Usage

```bash
python main.py --payload payloads/xss.json \
               --url https://target.com/search \
               --param q \
               --method GET \
               --obfuscate unicode
```

### Options

| Flag            | Required | Description                                          |
|-----------------|----------|------------------------------------------------------|
| `--payload`     | Yes      | Path to payload JSON (e.g. `payloads/sqli.json`)     |
| `--url`         | Yes      | Target URL                                           |
| `--param`       | Yes      | Parameter name to inject                             |
| `--method`      | No       | `GET` or `POST` (default: `GET`)                     |
| `--obfuscate`   | No       | Obfuscation method (see table above)                 |
| `--baseline`    | No       | Custom baseline value (default: `waf_baseline_probe`)|

---

## Example Output

```
[*] Target   : https://testphp.vulnweb.com/search.php
[*] Param    : q
[*] Payloads : 7
[*] Obfuscate: unicode
-----------------------------------------------------------------------
[*] Baseline — Status:200 Len:4819

  [UNICODE] script_alert          | PASSED  | Status:200 LenDiff:   12 Sim:0.994 TimeDiff:+0.03s ⚠ SUSPECTED
    ↳ context markers : ['<script']
    ↳ snippet         : ...type="text/javascript"><script>alert...
  [UNICODE] img_onerror           | BLOCKED | Status:403 LenDiff:  980 Sim:0.001 TimeDiff:+0.01s
  [UNICODE] svg_onload            | BLOCKED | Status:403 LenDiff:  980 Sim:0.001 TimeDiff:+0.01s

=======================================================================
  SUMMARY  |  Total:7  Passed WAF:2  Blocked:5  Suspected:1
=======================================================================
```

---

## Project Structure

```
WAF-AttackSuite/
├── main.py                  # Entry point
├── requirements.txt
├── modules/
│   ├── obfuscator.py        # 10 obfuscation methods
│   ├── injector.py          # HTTP GET/POST injection
│   ├── analyzer.py          # Response diff + WAF detection
│   └── payload_loader.py    # JSON payload loader with validation
└── payloads/
    ├── xss.json
    ├── sqli.json
    └── lfi.json
```

---

## Planned Improvements

- WAF fingerprinting (Cloudflare, AWS WAF, ModSecurity signatures)
- Header injection support (`User-Agent`, `Referer`, `X-Forwarded-For`)
- JSON/API body injection mode
- HTML and JSON report export
- Async scanning for speed

---

## Disclaimer

This tool is for authorized security testing and educational purposes only.
Do not use it against systems without explicit written permission.

---

## Author

Mohamed Abubakkar Siddik A — [github.com/siddik-tk](https://github.com/siddik-tk)
