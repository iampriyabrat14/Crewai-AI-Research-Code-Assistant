from flask import Flask, render_template, request
from crew.crew_setup import run_analytics
from charts import generate_chart

app = Flask(__name__)

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def analyze():
    query = request.form.get("query")

    try:
        df, report = run_analytics(query)
        chart = generate_chart(df)
    except Exception as e:
        return f"Error: {str(e)}"

    return render_template(
        "result.html",
        report=report,
        chart=chart,
        table=df.to_html(classes="table table-striped")
    )

if __name__ == "__main__":
    app.run(debug=True)
