import argparse, sqlite3, time, urllib.request, urllib.error
from pathlib import Path
DB=Path(__file__).with_name("checks.db")
def check(url):
    start=time.perf_counter()
    try:
        req=urllib.request.Request(url,headers={"User-Agent":"DevMonitor/1.0"})
        with urllib.request.urlopen(req,timeout=8) as response: status=response.status
        error=""
    except Exception as exc:
        status=0; error=str(exc)[:200]
    elapsed=round((time.perf_counter()-start)*1000,2)
    with sqlite3.connect(DB) as db:
        db.execute("CREATE TABLE IF NOT EXISTS checks(id INTEGER PRIMARY KEY,url TEXT,status INTEGER,elapsed_ms REAL,checked_at TEXT DEFAULT CURRENT_TIMESTAMP,error TEXT)")
        db.execute("INSERT INTO checks(url,status,elapsed_ms,error) VALUES(?,?,?,?)",(url,status,elapsed,error))
    return status,elapsed,error
def main():
    parser=argparse.ArgumentParser(description="Check authorized HTTP endpoints.")
    parser.add_argument("urls",nargs="+"); args=parser.parse_args()
    for url in args.urls:
        if not url.startswith(("http://","https://")): print(f"SKIP {url}: use http:// or https://");continue
        status,ms,error=check(url)
        print(f"{'UP' if 200<=status<400 else 'CHECK'} {url} | status={status or 'ERR'} | {ms} ms"+(f" | {error}" if error else ""))
if __name__=="__main__": main()
