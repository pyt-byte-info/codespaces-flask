from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def hello_world():
    name = request.args.get("name")
    return render_template("index.html", name=name)

@app.route("/hihi")
def illusion():
    return render_template("pg2.html", title="MANKEYful")

@app.route("/hiwi")
def story():
    return render_template("pg3.html", title="MANKEYful")

@app.post("/") # now we have GET and POST on the "/" route
def post_home():
    print(request.form["name"])
    return render_template("page2.html", name=request.form["name"])



@app.route("/hello/<name>")
def page2(name):
    # name = whatever you type in after the slash
    print(name)
    return render_template("index.html", name=name)
