from flask import Flask

# Create the Flask application
app = Flask(__name__)


# Static route: homepage
@app.route("/")
def index():
    return "Welcome to BookLoop!"


# Dynamic route: receives a name from the URL
@app.route("/greet/<name>")
def greet(name):
    return f"Hello, {name}! Welcome to BookLoop."


# Start the application
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)