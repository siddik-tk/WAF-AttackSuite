import requests
import html
import time

def send_payload(url,param,payload,method,timeout = 10):

    try:
        start = time.time()
        if method == "GET":
            r = requests.get(url,params={param:payload},timeout = timeout)
        else:
            r = requests.post(url,data={param:payload},timeout = timeout)
        elapsed = time.time()-start

        return {

            "status": r.status_code,
            "text": r.text,
            "length": len(r.text),
            "elapsed": elapsed,
            "headers": dict(r.headers),
            "final_url": r.url

        }

    except Exception as e:
        return {f"error" :  {e}}