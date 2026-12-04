
from flask import Flask, render_template
import webbrowser
from threading import Timer

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

if __name__ == "__main__":
    Timer(
        2,
        lambda: webbrowser.open("http://127.0.0.1:5000/")
    ).start()

    app.run(
        port=5000,
        debug=False
    )
