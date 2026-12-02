from flask import Flask, render_template, request
import re

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    score = 0
    rating = ""
    recommendations = []
    common_password = False
    checked = False

    if request.method == "POST":
        password = request.form.get("password", "")
        checked = True

        if len(password) >= 8:
            score += 25
        if re.search(r"[A-Z]", password):
            score += 15
        if re.search(r"[a-z]", password):
            score += 15
        if re.search(r"[0-9]", password):
            score += 15
        if re.search(r"[^A-Za-z0-9]", password):
            score += 15
        if len(password) >= 12:
            score += 15

        if score < 40:
            rating = "Weak"
        elif score < 60:
            rating = "Fair"
        elif score < 80:
            rating = "Good"
        else:
            rating = "Strong"

        common_passwords = [
            "12345", "password", "password123",
            "123456", "qwerty"
        ]
        common_password = password.lower() in common_passwords

        if len(password) < 8:
            recommendations.append("Use at least 8 characters.")
        if not re.search(r"[A-Z]", password):
            recommendations.append("Add an uppercase letter.")
        if not re.search(r"[a-z]", password):
            recommendations.append("Add a lowercase letter.")
        if not re.search(r"[0-9]", password):
            recommendations.append("Add a number.")
        if not re.search(r"[^A-Za-z0-9]", password):
            recommendations.append("Add a special character.")

    return render_template(
        "index.html",
        score=score,
        rating=rating,
        recommendations=recommendations,
        common_password=common_password,
        checked=checked
    )

if __name__ == "__main__":
    app.run(debug=True)
    