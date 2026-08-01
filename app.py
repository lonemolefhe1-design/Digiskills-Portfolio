from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return "Hello, My name is Lone Lame Molefhe. I am an aspiring Environmental Scientist."
if __name__ == "__main__":
    app.run(debug=True)    