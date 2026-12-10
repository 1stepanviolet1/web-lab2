from flask import Flask, send_from_directory


app = Flask(__name__, static_folder=None)


@app.get("/web/lab2", strict_slashes=False)
def lab2():
    return send_from_directory("web", "index.html")


@app.get("/web/lab2/style.css")
def stylesheet():
    return send_from_directory("web", "style.css")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80)
