Cloud Cost Optimization Dashboard

Overview

The Cloud Cost Optimization Dashboard is a web-based application that visualizes simulated cloud service costs.
It helps users monitor spending, analyze service usage, and identify areas where cloud costs can be optimized.

This project demonstrates data analysis, dashboard development, and cost monitoring concepts commonly used in cloud and DevOps environments.

Features

- Visualizes monthly cloud service costs
- Displays cost distribution using interactive charts
- Provides insights into high-cost services
- Simple and easy-to-use dashboard interface

Technologies Used

- Python
- Flask
- Pandas
- Chart.js
- HTML
- CSS

Project Structure

cloud-cost-dashboard
│
├── app.py
├── cost_data.csv
├── requirements.txt
│
├── templates
│   └── index.html
│
└── static
└── style.css

Installation

1. Clone the repository

git clone https://github.com/abinandhana1313-sys/cloud-cost-dashboard.git

2. Navigate to the project folder

cd cloud-cost-dashboard

3. Install dependencies

pip install -r requirements.txt

Run the Application

python app.py

Then open your browser and go to:

http://127.0.0.1:5000

Use Case

Organizations often monitor cloud spending to control infrastructure costs.
This dashboard simulates that process by analyzing service cost data and presenting it through visual charts.

Future Improvements

- Add real cloud API integration
- Include cost prediction using machine learning
- Add user authentication for secure access

Author

Abinandhana
