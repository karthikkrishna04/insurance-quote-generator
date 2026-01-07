from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

def assess_risk(age, city, smoker):
    risk = 0
    if age > 45:
        risk += 2
    elif age > 30:
        risk += 1
    if city.lower() in ["bangalore", "mumbai", "delhi", "chennai"]:
        risk += 1
    if smoker == "yes":
        risk += 2
    if risk <= 1:
        return "Low"
    elif risk <= 3:
        return "Medium"
    else:
        return "High"

def calculate_premium(age, risk_level):
    premium = 5000
    if age > 45:
        premium += 2000
    elif age > 30:
        premium += 1000
    if risk_level == "Medium":
        premium += 1500
    elif risk_level == "High":
        premium += 3000
    return premium

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get_quote", methods=["POST"])
def get_quote():
    data = request.json
    risk_level = assess_risk(int(data["age"]), data["city"], data["smoker"])
    premium = calculate_premium(int(data["age"]), risk_level)
    return jsonify({
        "risk_level": risk_level,
        "plans": [
            {"plan": "Basic", "coverage": "₹5 Lakhs", "premium": premium - 1500},
            {"plan": "Recommended", "coverage": "₹10 Lakhs", "premium": premium},
            {"plan": "Premium", "coverage": "₹20 Lakhs", "premium": premium + 3000}
        ]
    })

if __name__ == "__main__":
    app.run(debug=True)
