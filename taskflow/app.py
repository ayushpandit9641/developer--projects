from flask import Flask,request,redirect,render_template_string
import sqlite3
from pathlib import Path
app=Flask(__name__); DB=Path(__file__).with_name("tasks.db")
def db():
 c=sqlite3.connect(DB);c.row_factory=sqlite3.Row
 c.execute("CREATE TABLE IF NOT EXISTS tasks(id INTEGER PRIMARY KEY,title TEXT NOT NULL,priority TEXT NOT NULL DEFAULT 'Normal',done INTEGER NOT NULL DEFAULT 0)")
 return c
PAGE='''<!doctype html><title>TaskFlow</title><h1>TaskFlow</h1><form method="post" action="/add"><input name="title" placeholder="Task title" required><select name="priority"><option>Low</option><option selected>Normal</option><option>High</option></select><button>Add task</button></form><ul>{% for t in tasks %}<li>{% if t.done %}<s>{{t.title}}</s>{% else %}{{t.title}}{% endif %} — {{t.priority}} <form style="display:inline" method="post" action="/toggle/{{t.id}}"><button>{{'Reopen' if t.done else 'Complete'}}</button></form><form style="display:inline" method="post" action="/delete/{{t.id}}"><button>Delete</button></form></li>{% endfor %}</ul>'''
@app.get("/")
def home():
 with db() as c: tasks=c.execute("SELECT * FROM tasks ORDER BY done, CASE priority WHEN 'High' THEN 0 WHEN 'Normal' THEN 1 ELSE 2 END,id DESC").fetchall()
 return render_template_string(PAGE,tasks=tasks)
@app.post("/add")
def add():
 title=request.form.get("title","").strip(); priority=request.form.get("priority","Normal")
 if title and priority in {"Low","Normal","High"}:
  with db() as c:c.execute("INSERT INTO tasks(title,priority) VALUES(?,?)",(title,priority))
 return redirect("/")
@app.post("/toggle/<int:task_id>")
def toggle(task_id):
 with db() as c:c.execute("UPDATE tasks SET done=1-done WHERE id=?",(task_id,))
 return redirect("/")
@app.post("/delete/<int:task_id>")
def delete(task_id):
 with db() as c:c.execute("DELETE FROM tasks WHERE id=?",(task_id,))
 return redirect("/")
if __name__=="__main__":app.run(debug=True)
