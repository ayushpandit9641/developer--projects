import csv,json,sys,html
from collections import Counter
from pathlib import Path
def profile(path):
    with open(path,newline="",encoding="utf-8-sig") as f:
        reader=csv.DictReader(f); rows=list(reader); columns=reader.fieldnames or []
    summary={"file":Path(path).name,"rows":len(rows),"columns":len(columns),"fields":{}}
    for col in columns:
        vals=[r.get(col,"") for r in rows]; present=[v for v in vals if v.strip()]
        numeric=bool(present) and all(is_number(v) for v in present)
        summary["fields"][col]={"missing":len(vals)-len(present),"type":"number" if numeric else "text","unique":len(set(present)),"sample":present[:3]}
    return summary
def is_number(v):
    try: float(v); return True
    except (ValueError,TypeError): return False
def main():
    if len(sys.argv)!=2: print("Usage: python profiler.py file.csv"); raise SystemExit(2)
    data=profile(sys.argv[1]); base=Path(sys.argv[1]).stem
    Path(base+"_summary.json").write_text(json.dumps(data,indent=2),encoding="utf-8")
    rows="".join(f"<tr><td>{html.escape(k)}</td><td>{v['type']}</td><td>{v['missing']}</td><td>{v['unique']}</td></tr>" for k,v in data["fields"].items())
    page=f"<!doctype html><meta charset='utf-8'><title>CSV Insight</title><h1>CSV Insight report</h1><p>{data['rows']} rows · {data['columns']} columns</p><table border='1' cellpadding='8'><tr><th>Field</th><th>Type</th><th>Missing</th><th>Unique</th></tr>{rows}</table>"
    Path(base+"_report.html").write_text(page,encoding="utf-8")
    print(json.dumps(data,indent=2)); print(f"Created {base}_summary.json and {base}_report.html")
if __name__=="__main__": main()
