import requests
import time


def send_payload(url: str, param: str, payload: str, method: str, timeout: int = 10) -> dict:
    try:
        start = time.time()
        if method == "GET":
            r = requests.get(url, params={param: payload}, timeout=timeout)
        else:
            r = requests.post(url, data={param: payload}, timeout=timeout)
        elapsed = time.time() - start

        return {
            "status": r.status_code,
            "text": r.text,
            "length": len(r.text),
            "elapsed": elapsed,
            "headers": dict(r.headers),
            "final_url": r.url,
        }

    except requests.exceptions.Timeout:
        return {"error": "Request timed out"}
    except requests.exceptions.ConnectionError:
        return {"error": "Connection error — check URL"}
    except Exception as e:
        return {"error": str(e)}
