import argparse
import sys
from modules.payload_loader import load_items, PayloadLoadError
from modules.obfuscator import OBFUSCATOR
from modules.injector import send_payload
from modules.analyzer import payload_analyzer

BANNER = r"""
 ██╗    ██╗ █████╗ ███████╗      █████╗ ████████╗████████╗ █████╗  ██████╗██╗  ██╗
 ██║    ██║██╔══██╗██╔════╝     ██╔══██╗╚══██╔══╝╚══██╔══╝██╔══██╗██╔════╝██║ ██╔╝
 ██║ █╗ ██║███████║█████╗       ███████║   ██║      ██║   ███████║██║     █████╔╝
 ██║███╗██║██╔══██║██╔══╝       ██╔══██║   ██║      ██║   ██╔══██║██║     ██╔═██╗
 ╚███╔███╔╝██║  ██║██║          ██║  ██║   ██║      ██║   ██║  ██║╚██████╗██║  ██╗
  ╚══╝╚══╝ ╚═╝  ╚═╝╚═╝          ╚═╝  ╚═╝   ╚═╝      ╚═╝   ╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝

  WAF-AttackSuite — Payload Obfuscation & WAF Bypass Framework
  Author  : Mohamed Abubakkar Siddik A
  GitHub  : github.com/siddik-tk
  Use only on systems you have explicit permission to test.
"""

OBFUSCATION_HELP = "Available: " + ", ".join(OBFUSCATOR.keys())


def print_result(label: str, analysis: dict, obf_method: str = None) -> None:
    tag = f"[{obf_method.upper()}]" if obf_method else "[RAW]"

    if "error" in analysis:
        print(f"  {tag} {label:25s} -> ERROR: {analysis['error']}")
        return

    status  = analysis["injection"]["status"]
    ld      = analysis["length_difference"]
    sim     = analysis["similarity"]
    td      = analysis["time_diff"]
    blocked = "BLOCKED" if analysis["waf_blocked"] else "PASSED "
    suspected = "⚠ SUSPECTED" if analysis["suspected"] else ""

    print(f"  {tag} {label:25s} | {blocked} | "
          f"Status:{status} LenDiff:{ld:>5} Sim:{sim:.3f} TimeDiff:{td:+.2f}s {suspected}")

    if analysis["html_context"]["markers_found"]:
        print(f"    ↳ context markers : {analysis['html_context']['markers_found']}")
        print(f"    ↳ snippet         : ...{analysis['html_context']['snippet'].strip()}...")


def run_scan(args) -> None:
    print(BANNER)

    try:
        payloads = load_items(args.payload)
    except PayloadLoadError as e:
        print(f"[!] Payload load failed: {e}")
        sys.exit(1)

    print(f"[*] Target   : {args.url}")
    print(f"[*] Param    : {args.param}")
    print(f"[*] Method   : {args.method}")
    print(f"[*] Payloads : {len(payloads)}")
    print(f"[*] Obfuscate: {args.obfuscate or 'none (raw)'}")
    print("-" * 75)

    # Baseline request with a benign value
    base_val = args.baseline or "waf_baseline_probe"
    print(f"[*] Sending baseline with value: '{base_val}'")
    base_res = send_payload(args.url, args.param, base_val, args.method)
    if base_res.get("error"):
        print(f"[!] Baseline request failed: {base_res['error']}")
        sys.exit(1)
    print(f"[*] Baseline — Status:{base_res['status']} Len:{base_res['length']}\n")

    passed = blocked = suspected = 0

    for item in payloads:
        label = item["label"]
        value = item["value"]

        if args.obfuscate:
            obf_fn = OBFUSCATOR[args.obfuscate]
            final_payload = obf_fn(value)
        else:
            final_payload = value

        result = send_payload(args.url, args.param, final_payload, args.method)
        analysis = payload_analyzer(base_res, result, final_payload)

        print_result(label, analysis, args.obfuscate)

        if "error" not in analysis:
            if analysis["waf_blocked"]:
                blocked += 1
            else:
                passed += 1
            if analysis["suspected"]:
                suspected += 1

    print("\n" + "=" * 75)
    print(f"  SUMMARY  |  Total:{len(payloads)}  Passed WAF:{passed}  Blocked:{blocked}  Suspected:{suspected}")
    print("=" * 75)


def main():
    parser = argparse.ArgumentParser(
        description="WAF-AttackSuite — Payload Obfuscation & WAF Bypass Framework"
    )
    parser.add_argument("--payload",   required=True,
                        help="Path to payload JSON file (e.g. payloads/xss.json)")
    parser.add_argument("--url",       required=True,
                        help="Target URL (must have permission to test)")
    parser.add_argument("--param",     required=True,
                        help="Parameter name to inject (e.g. 'q', 'id', 'search')")
    parser.add_argument("--method",    choices=["GET", "POST"], default="GET",
                        help="HTTP method (default: GET)")
    parser.add_argument("--obfuscate", choices=OBFUSCATOR.keys(),
                        help=OBFUSCATION_HELP)
    parser.add_argument("--baseline",
                        help="Custom baseline value (default: 'waf_baseline_probe')")
    args = parser.parse_args()
    run_scan(args)


if __name__ == "__main__":
    main()
