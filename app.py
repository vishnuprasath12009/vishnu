from flask import Flask, Response, render_template

app = Flask(__name__, static_folder="static", static_url_path="/static")

PUBLIC_URL = "https://vishnuprasath.shop/"


@app.route("/")
def home():
    return render_template("home.html", public_url=PUBLIC_URL)


@app.route("/robots.txt")
def robots():
    content = f"User-agent: *\nAllow: /\nSitemap: {PUBLIC_URL}sitemap.xml\n"
    return Response(content, mimetype="text/plain")


@app.route("/sitemap.xml")
def sitemap():
    content = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        f"<url><loc>{PUBLIC_URL}</loc></url></urlset>"
    )
    return Response(content, mimetype="application/xml")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
