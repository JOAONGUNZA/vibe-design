from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    # APAGUE a linha antiga e coloque esta:
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)