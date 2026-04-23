from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Harshith</h1>
    <p>Student | AI Enthusiast</p>
    <p>Email: harshith@email.com</p>
    <p>Course: Information Technology</p>
    <p>Branch: I S E</p>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)