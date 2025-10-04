from email.parser import Parser

from modules.payload_loader import load_items
import argparse
from modules.obfuscator import OBFUSCATOR
from modules.injector import send_payload
from modules.analyzer import payload_analyzer


def main():
    parser = argparse.ArgumentParser(description=" an obfuscation engine ")
    parser.add_argument("--payload",required=True,help = "Path to payload JSON file (e.g., payloads/xss.json)")
    parser.add_argument("--obfuscate",choices= OBFUSCATOR.keys(),help= "Obfuscation method (hint: check banner for various obfuscations)")
    parser.add_argument("--url",required = True, help = "type the url to inject")
    parser.add_argument("--param",required=True, help="Parameter name to inject, e.g., 'name'")
    parser.add_argument("--method",choices=["GET", "POST"], default="GET", help="HTTP method to use")
    parser.add_argument("--baseline",help="Optional baseline value (default: 'waf_attacksuite_benchmark')")
    args = parser.parse_args()

    data = load_items(args.payload)

    print(f"[+] injecting {len(data)} payloads to {args.url}")

    base_val = args.baseline or "waf_attacksuite_benchmark"
    base_res = send_payload(args.url,args.param,data['value'],args.method)

    for i in data:
        value = i["value"]
        obs = ""
        if args.obfuscate:
            obs = OBFUSCATOR[args.obfuscate](value)
            print(f"[{args.obfuscate.upper()}] {i['label']:20s} -> {obs}")
            result = send_payload(args.url,args.param,obs,args.method)

            print(f"[{args.obfuscate or 'RAW'}] {i['label']:20s} -> "
                  f"Status:{result.get('status')} | Len:{result.get('length')} ")
        else:
            print(f"[RAW] {i['label']:20s} -> {value}")
            result = send_payload(args.url, args.param, value,args.method)

            print(f"['RAW'] {i['label']:20s} -> "
                  f"Status:{result.get('status')} | Len:{result.get('length')} ")
        if obs:
            analysis = payload_analyzer(base_res,result,obs)
        else:
            analysis = payload_analyzer(base_res, result, value)

        if "error" in analysis:
            print(f"[!] {i['label']:20s} -> Error: {analysis['error']}")
            continue

        print(f" {i['label']:20s} -> Status:{analysis['injection']['status']} "
              f"| LenDiff:{analysis['length_difference']} | Sim:{analysis['similarity']:.3f} "
              f"| TimeDiff:{analysis['time_diff']} | Suspected:{analysis['suspected']}")

        if analysis['html_context']['context']:
            print(f" context: {analysis['html_context']['context']} \n snippet: {analysis['html_context']['snippet']}")
if __name__ == "__main__":
    main()


