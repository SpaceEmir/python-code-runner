from flask import Flask, render_template, request
import io
from contextlib import redirect_stdout

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = ""
    if request.method == "POST":
        f = io.StringIO()
        code = request.form["code"]
        with redirect_stdout(f):
            exec(code)
        
        result = f.getvalue()
    
    return render_template("index.html", output=result)

app.run(debug=True)