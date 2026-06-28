from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Welcome to My DevOps Project</h1>
    <h2>Application Version 1.0</h2>
    """

if __name__ == "__main__":
    app.run(debug=True)