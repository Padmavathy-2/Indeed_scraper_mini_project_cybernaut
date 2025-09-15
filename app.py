from flask import Flask, render_template, request, send_file
from scraper import scrape_indeed

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/scrape", methods=["POST"])
def scrape():
    positions = request.form["positions"].split(",")
    location = request.form["location"]
    country = request.form.get("country", "US")

    jobs = scrape_indeed([p.strip() for p in positions], location, country)

    return render_template("results.html", jobs=jobs)

@app.route("/download/<filetype>")
def download(filetype):
    if filetype == "json":
        return send_file("indeed_jobs.json", as_attachment=True)
    elif filetype == "excel":
        return send_file("indeed_jobs.xlsx", as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)
