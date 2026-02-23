# 🧮 Scientific Calculator

A web-based **Scientific Calculator** built with **Python (Flask)** on the backend and plain **HTML / CSS / JavaScript** on the frontend. It supports standard arithmetic as well as a full suite of scientific operations with a persistent calculation history.

---

## ✨ Features

- **Basic Arithmetic** — addition, subtraction, multiplication, division, modulo
- **Scientific Functions** — `sin`, `cos`, `tan`, `log` (base-10), `ln` (natural log), `√` (square root), `!` (factorial)
- **Mathematical Constants** — `π` (pi) and `e` (Euler's number)
- **Angle Mode Toggle** — switch between **Degrees** and **Radians** for trig functions
- **Calculation History** — view a reverse-chronological list of all past calculations in the current session
- **Clean Dark UI** — minimal, responsive interface with an orange accent

---

## 🗂️ Project Structure

```
Calculator/
├── app.py              # Flask application & ScientificCalculator backend logic
├── requirements.txt    # Python dependencies
├── templates/
│   └── index.html      # Frontend UI (HTML + JavaScript)
└── static/
    └── style.css       # Styling
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- pip

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd Calculator
   ```

2. **Create and activate a virtual environment** *(recommended)*
   ```bash
   python3 -m venv venv
   source venv/bin/activate      # macOS / Linux
   venv\Scripts\activate         # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

### Running the App

```bash
python app.py
```

The server starts in debug mode. Open your browser and navigate to:

```
http://127.0.0.1:5000
```

---

## 🔌 API Endpoints

| Method | Endpoint      | Description                                  |
|--------|---------------|----------------------------------------------|
| GET    | `/`           | Serves the calculator UI                     |
| POST   | `/calculate`  | Evaluates a mathematical expression          |
| POST   | `/function`   | Applies a scientific function to a value     |
| POST   | `/mode`       | Sets the angle mode (`deg` or `rad`)         |
| GET    | `/history`    | Returns the full calculation history (newest first) |

### Example Request — `/calculate`

```json
POST /calculate
{ "expression": "3 * (2 + 5)" }
```

```json
{ "result": "21" }
```

### Example Request — `/function`

```json
POST /function
{ "func": "sqrt", "value": "144" }
```

```json
{ "result": "12.0" }
```

---

## 🛠️ Tech Stack

| Layer    | Technology          |
|----------|---------------------|
| Backend  | Python 3, Flask     |
| Frontend | HTML, CSS, JavaScript (Fetch API) |
| Math     | Python `math` module |

---

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).
