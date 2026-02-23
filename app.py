from flask import Flask, render_template, request, jsonify
import math

app = Flask(__name__)

# ================= BACKEND =================
class ScientificCalculator:
    def __init__(self):
        self.history_stack = []
        self.mode = "deg"

    def set_mode(self, mode):
        self.mode = mode

    def add_history(self, exp, res):
        self.history_stack.append(f"{exp} = {res}")

    def evaluate(self, exp):
        exp = exp.replace("π", str(math.pi)).replace("e", str(math.e))
        res = eval(exp)
        self.add_history(exp, res)
        return res

    def apply_func(self, func, x):
        x = float(x)
        if func in ["sin", "cos", "tan"]:
            if self.mode == "deg":
                x = math.radians(x)
            res = getattr(math, func)(x)
        elif func == "log":
            res = math.log10(x)
        elif func == "ln":
            res = math.log(x)
        elif func == "sqrt":
            res = math.sqrt(x)
        elif func == "fact":
            res = math.factorial(int(x))
        else:
            return "Error"

        self.add_history(f"{func}({x})", res)
        return res


calc = ScientificCalculator()

# ================= ROUTES =================
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/calculate", methods=["POST"])
def calculate():
    data = request.json
    exp = data["expression"]
    try:
        result = calc.evaluate(exp)
        return jsonify(result=str(result))
    except:
        return jsonify(result="Error")

@app.route("/function", methods=["POST"])
def function():
    data = request.json
    func = data["func"]
    value = data["value"]
    try:
        result = calc.apply_func(func, value)
        return jsonify(result=str(result))
    except:
        return jsonify(result="Error")

@app.route("/mode", methods=["POST"])
def mode():
    calc.set_mode(request.json["mode"])
    return jsonify(status="OK")

@app.route("/history")
def history():
    return jsonify(calc.history_stack[::-1])


if __name__ == "__main__":
    app.run(debug=True)
