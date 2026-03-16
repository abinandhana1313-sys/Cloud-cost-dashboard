from flask import Flask, render_template
import pandas as pd

app = Flask(__name__)

@app.route('/')
def dashboard():
    data = pd.read_csv("cost_data.csv")
    services = data["Service"].tolist()
    costs = data["MonthlyCost"].tolist()

    total_cost = sum(costs)

    return render_template(
        "index.html",
        services=services,
        costs=costs,
        total_cost=total_cost
    )

if __name__ == "__main__":
    app.run(debug=True)