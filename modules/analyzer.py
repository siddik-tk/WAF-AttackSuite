import difflib
import html

def payload_analyzer(base_res,inj_res, payload):

    if base_res.get("error") :
        return {"error": base_res['error']}

    if inj_res.get("error"):
        return {"error": inj_res["error"]}

    base_text = html.unescape(base_res["text"]).lower()
    inj_text= html.unescape(inj_res["text"]).lower()

    len_diff = abs(len(base_res['text']) - len(inj_res['text']))
    similarity = difflib.SequenceMatcher(None,base_text,inj_text).ratio()
    time_diff = (inj_res["elapsed"] or 0) - (base_res["elapsed"] or 0)

    score = 0
    if base_res['status'] != inj_res['status']:
        score += 2
    if len_diff >= 20:
        score += 2
    if similarity < 0.98:
        score += 1
    if time_diff > 1.5:
        score += 2

    suspected = score >= 3

    context = []
    snippet = ""
    markers = ["<script", "onerror", "alert", "union", "select", "etc/passwd"]

    for m in markers:
        if m in inj_text:
            context.append(m)

            idx = inj_text.find(m)
            snippet = inj_text[max(0, idx - 40):idx + 40]
            break

    return {
        "baseline": {"status": base_res["status"], "length": base_res["length"]},
        "injection": {"status": inj_res["status"], "length": inj_res["length"]},
        f"length_difference": len_diff,
        f"similarity": similarity,
        "time_diff": round(time_diff, 3),
        f"score": score,
        f"suspected": suspected,
        "html_context": {"context": context, "snippet": snippet}
    }