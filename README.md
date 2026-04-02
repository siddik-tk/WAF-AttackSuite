# 🛡️ WAF-AttackSuite  
**Automated Payload Obfuscator & WAF Bypass Framework**

## 📌 Overview
WAF-AttackSuite is an offensive security framework designed to bypass Web Application Firewalls (WAFs) using advanced payload obfuscation and evasion techniques.  
It automates payload mutation, encoding, and delivery to identify weak filtering logic in modern web defenses.

---

## 🚀 Features
- 🔄 Payload Obfuscation Engine  
  - Encoding (URL, Base64, Unicode, Hex)  
  - Case manipulation, randomization  
  - Inline comment injection  
  - String splitting & concatenation  

- 🧠 Smart Bypass Techniques  
  - WAF fingerprint-based payload adaptation  
  - Signature evasion strategies  
  - Multi-layer encoding chains  

- ⚡ Automated Injection Engine  
  - Parameter fuzzing  
  - GET/POST/Headers injection  
  - Support for JSON & API endpoints  

- 📊 Response Analyzer  
  - Detects blocked vs bypassed responses  
  - Status code + length + keyword analysis  
  - False positive reduction logic  

- 🧪 Attack Modules  
  - XSS payload bypass  
  - SQL Injection bypass  
  - Command Injection fuzzing  
  - Custom payload support  

---

## 🏗️ Architecture
```
                +----------------------+
                |   Target Application |
                +----------+-----------+
                           |
                    [HTTP Requests]
                           |
        +------------------v------------------+
        |        Injection Engine             |
        +------------------+------------------+
                           |
        +------------------v------------------+
        |     Payload Obfuscation Engine      |
        +------------------+------------------+
                           |
        +------------------v------------------+
        |        Response Analyzer            |
        +------------------+------------------+
                           |
                   [Bypass Results]
```

---

## 🛠️ Tech Stack
- Language: Python  
- Libraries: requests, re, json  
- Tools Integration: Burp Suite (optional), ffuf-style fuzzing logic  

---

## ⚙️ Installation
```bash
git clone https://github.com/siddik-tk/WAF-AttackSuite.git
cd WAF-AttackSuite
pip install -r requirements.txt
```

---

## ▶️ Usage
```bash
python waf_attacksuite.py -u https://target.com \
                         -p "id=1" \
                         -m GET \
                         --module sqli
```

### Options
```
-u         Target URL  
-p         Parameters (e.g., id=1&name=test)  
-m         Method (GET/POST)  
--module   Attack type (xss, sqli, cmdi)  
--headers  Custom headers  
--proxy    Use Burp proxy  
```

---

## 🧪 Example
```bash
python waf_attacksuite.py -u https://testphp.vulnweb.com \
                         -p "id=1" \
                         --module sqli
```

✔ Automatically generates obfuscated SQLi payloads  
✔ Detects WAF filtering behavior  
✔ Outputs successful bypass attempts  

---

## 📂 Project Structure
```
WAF-AttackSuite/
│
├── core/
│   ├── obfuscator.py
│   ├── injector.py
│   ├── analyzer.py
│
├── payloads/
│   ├── xss.txt
│   ├── sqli.txt
│   ├── cmdi.txt
│
├── modules/
│   ├── xss_bypass.py
│   ├── sqli_bypass.py
│
├── utils/
│   ├── helpers.py
│
├── waf_attacksuite.py
└── README.md
```

---

## ⚠️ Disclaimer
This tool is intended only for authorized security testing and educational purposes.  
Do not use it on systems without explicit permission.

---

## 🔥 Future Improvements
- WAF fingerprinting (Cloudflare, AWS WAF, Akamai)  
- ML-based payload mutation  
- GUI dashboard  
- Parallel scanning (async)  

---

## 👨‍💻 Author
Mohamed Abubakkar Siddik A  
Cybersecurity Learner | Ethical Hacking Enthusiast  
