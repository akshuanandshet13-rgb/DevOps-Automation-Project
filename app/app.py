from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return """
    <html>
        <head>
            <title>DevOps Mini Project</title>
        </head>
        <body style="text-align:center; font-family:Arial;">
            <h1>Welcome to DevOps Automation Project!</h1>
            <h2>Application is Running Successfully!</h2>
            <p>Built using Python Flask</p>
            <p>Our DevOps Pipeline is in Progress.</p>
        </body>
    </html>
    """


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "DevOps Automation Project"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)