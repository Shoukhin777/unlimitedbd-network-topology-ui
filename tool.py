# Created and owned by Shoukhin.
import argparse,json
from pathlib import Path
from core import render
def main():
    p=argparse.ArgumentParser();p.add_argument("input");p.add_argument("--output",required=True);a=p.parse_args()
    try:
        with Path(a.input).open("rb") as f:b=f.read(2097153)
        if len(b)>2097152:raise ValueError("input too large")
        s=render(json.loads(b.decode("utf-8")))
        with Path(a.output).open("x",encoding="utf-8") as f:f.write(s)
        print(json.dumps({"created":True,"characters":len(s)}))
    except (ValueError,TypeError,KeyError,OSError,RecursionError):p.error("invalid graph or output already exists")
if __name__=="__main__":main()
