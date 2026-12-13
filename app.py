
from flask import Flask, request, render_template_string
import math

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Karl Pearson Calculator</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: #eef2f7;
            margin: 0;
            padding: 40px 15px;
        }

        .container {
            max-width: 650px;
            margin: auto;
            background: white;
            padding: 30px;
            border-radius: 15px;
            box-shadow: 0 4px 15px #0002;
        }

        h1 {
            text-align: center;
            color: #234b82;
        }

        p {
            text-align: center;
            color: #666;
        }

        label {
            display: block;
            margin-top: 20px;
            font-weight: bold;
        }

        textarea {
            width: 100%;
            box-sizing: border-box;
            height: 80px;
            padding: 12px;
            margin-top: 8px;
            border: 1px solid #ccc;
            border-radius: 8px;
            font-size: 16px;
        }

        button {
            width: 100%;
            padding: 14px;
            margin-top: 25px;
            background: #2563eb;
            color: white;
            border: none;
            border-radius: 8px;
            font-size: 17px;
            cursor: pointer;
        }

        button:hover {
            background: #1749b5;
        }

        .result {
            margin-top: 25px;
            padding: 20px;
            background: #e8f5e9;
            border-radius: 10px;
            text-align: center;
        }

        .error {
            background: #ffebee;
            padding: 12px;
            margin-top: 20px;
            color: #b71c1c;
            border-radius: 8px;
        }

        .value {
            font-size: 32px;
            color: #16803c;
            font-weight: bold;
        }
    </style>
</head>

<body>

<div class="container">

    <h1>Karl Pearson's Correlation</h1>

    <p>Calculate the coefficient of correlation easily.</p>

    <form method="POST">

        <label>Enter X values:</label>
        <textarea name="x" placeholder="Example: 1, 2, 3, 4, 5"
        required>{{ x or '' }}</textarea>

        <label>Enter Y values:</label>
        <textarea name="y" placeholder="Example: 2, 4, 6, 8, 10"
        required>{{ y or '' }}</textarea>

        <button type="submit">Calculate Correlation</button>

    </form>

    {% if result is not none %}
    <div class="result">
        <h2>Calculation Result</h2>

        <div class="value">{{ "%.4f"|format(result) }}</div>

        <h3>{{ interpretation }}</h3>
    </div>
    {% endif %}

    {% if error %}
    <div class="error">
        {{ error }}
    </div>
    {% endif %}

</div>

</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def home():

    result = None
    interpretation = ""
    error = ""
    x_text = ""
    y_text = ""

    if request.method == "POST":

        x_text = request.form.get("x", "")
        y_text = request.form.get("y", "")

        try:
            x = [float(i.strip()) for i in x_text.split(",")]
            y = [float(i.strip()) for i in y_text.split(",")]

            if len(x) != len(y):
                raise ValueError("X and Y must have the same number of values.")

            n = len(x)

            if n < 2:
                raise ValueError("Enter at least two pairs of values.")

            sum_x = sum(x)
            sum_y = sum(y)
            sum_xy = sum(a*b for a, b in zip(x, y))
            sum_x2 = sum(a*a for a in x)
            sum_y2 = sum(b*b for b in y)

            numerator = n * sum_xy - sum_x * sum_y

            denominator = math.sqrt(
                (n * sum_x2 - sum_x**2) *
                (n * sum_y2 - sum_y**2)
            )

            if denominator == 0:
                raise ValueError(
                    "Correlation cannot be calculated when either variable is constant."
                )

            result = numerator / denominator

            if result > 1:
                result = min(result, 1.0)
            elif result < -1:
                result = max(result, -1.0)

            if math.isclose(result, 1.0, abs_tol=1e-10):
                interpretation = "Perfect Positive Correlation"
            elif math.isclose(result, -1.0, abs_tol=1e-10):
                interpretation = "Perfect Negative Correlation"
            elif result > 0:
                interpretation = "Positive Correlation"
            elif result < 0:
                interpretation = "Negative Correlation"
            else:
                interpretation = "Zero Linear Correlation"

        except ValueError as e:
            error = str(e)
            result = None

        except Exception:
            error = "Please enter valid numerical values separated by commas."

    return render_template_string(
        HTML,
        result=result,
        interpretation=interpretation,
        error=error,
        x=x_text,
        y=y_text
    )


if __name__ == "__main__":
    app.run(debug=True)
