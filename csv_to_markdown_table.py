import argparse, csv, sys
def to_table(rows):
    if not rows: return ""
    width=max(len(r) for r in rows)
    rows=[r+[""]*(width-len(r)) for r in rows]
    esc=lambda c: str(c).replace("|","\\|").replace("\n"," ")
    head="| "+" | ".join(esc(c) for c in rows[0])+" |"
    sep="| "+" | ".join("---" for _ in rows[0])+" |"
    body=["| "+" | ".join(esc(c) for c in r)+" |" for r in rows[1:]]
    return "\n".join([head,sep]+body)+"\n"
def main(argv=None):
    p=argparse.ArgumentParser(description="CSV to Markdown table")
    p.add_argument("input",nargs="?"); p.add_argument("--limit",type=int)
    a=p.parse_args(argv)
    fh=open(a.input,newline="",encoding="utf-8-sig") if a.input else sys.stdin
    rows=list(csv.reader(fh))
    if a.limit: rows=rows[:a.limit+1]
    sys.stdout.write(to_table(rows)); return 0
if __name__=="__main__": raise SystemExit(main())
