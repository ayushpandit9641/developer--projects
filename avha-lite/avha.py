import ast,operator,json
from pathlib import Path
from datetime import datetime
NOTES=Path(__file__).with_name("notes.json")
OPS={ast.Add:operator.add,ast.Sub:operator.sub,ast.Mult:operator.mul,ast.Div:operator.truediv,ast.Pow:operator.pow,ast.USub:operator.neg,ast.UAdd:operator.pos}
def calc(node):
 if isinstance(node,ast.Expression):return calc(node.body)
 if isinstance(node,ast.Constant) and isinstance(node.value,(int,float)):return node.value
 if isinstance(node,ast.BinOp) and type(node.op) in OPS:
  if isinstance(node.op,ast.Pow) and abs(calc(node.right))>8: raise ValueError("Exponent too large")
  return OPS[type(node.op)](calc(node.left),calc(node.right))
 if isinstance(node,ast.UnaryOp) and type(node.op) in OPS:return OPS[type(node.op)](calc(node.operand))
 raise ValueError("Only basic arithmetic is allowed")
def load():
 try:return json.loads(NOTES.read_text(encoding="utf-8"))
 except (FileNotFoundError,json.JSONDecodeError):return []
def main():
 print("AVHA Lite — type help for commands")
 while True:
  cmd=input("avha> ").strip()
  if cmd in {"exit","quit"}:break
  if cmd=="help":print("time | calc 2*(3+4) | note your text | notes | exit")
  elif cmd=="time":print(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
  elif cmd.startswith("calc "):
   try:print(calc(ast.parse(cmd[5:],mode="eval")))
   except Exception as e:print("Cannot calculate:",e)
  elif cmd.startswith("note "):
   notes=load();notes.append({"text":cmd[5:],"created":datetime.now().isoformat(timespec="seconds")});NOTES.write_text(json.dumps(notes,indent=2),encoding="utf-8");print("Saved.")
  elif cmd=="notes":
   for i,n in enumerate(load(),1):print(f"{i}. {n['text']} ({n['created']})")
  else:print("Unknown command. Type help.")
if __name__=="__main__":main()
