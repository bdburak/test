from flask import Flask

app = Flask(__name__)


@app.route("/")
def hello_world():
    return (
        "Hello, World! This is my Flask app running in a Docker container for Vast.ai!"
    )


# It's often necessary for services in containers to listen on all interfaces (0.0.0.0)
# Vast.ai typically maps ports, so the app needs to be accessible inside the container.
if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
