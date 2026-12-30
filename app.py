from flask import Flask, render_template, jsonify

app = Flask(__name__)

JOBS = [{
    'id': 1,
    "Name": "Data Scientist",
    "Location": "Bengaluru, India"
}, {
    'id': 2,
    "Name": "Data Analyst",
    "Location": "Delhi, India"
}, {
    'id': 3,
    "Name": "Data Scientist",
    "Location": "Remote, India"
}, {
    'id': 4,
    "Name": "Data Scientist",
    "Location": "NYC, USA"
}]


@app.route('/')
def hello_world():
  return render_template('home.html', jobs=JOBS)


@app.route('/about')
def about():
  return render_template('about.html')


@app.route('/jobs')
def jobs():
  return jsonify(JOBS)


@app.route('/jobs/<int:job_id>')
def job_detail(job_id):
    """Return one fixture record; no application submission is implemented."""
    job = next((item for item in JOBS if item["id"] == job_id), None)
    if job is None:
        return jsonify({"error": "Job not found"}), 404
    return jsonify(job)


if __name__ == "__main__":
    app.run(host="127.0.0.1", debug=False)
