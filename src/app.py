from flask import Flask, render_template

# Create the Flask application
app = Flask(
    __name__,
    template_folder="templates",
    static_folder="bookloop/static"
)


# Homepage
@app.route("/")
def index():
    return render_template("index.html")


# Dynamic route
@app.route("/greet/<name>")
def greet(name):
    return f"Hello, {name}! Welcome to BookLoop."


# Start the application
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)