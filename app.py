from flask import Flask, render_template, request
import P3repo as p3
import csv, os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def load_symbols():
    symbols = []
    path = os.path.join(BASE_DIR, "stocks.csv")
    if not os.path.exists(path):
        return []

    with open(path, newline='') as f:
        for row in csv.reader(f):
            if row:
                symbols.append(row[0].strip())
    return symbols
    
@app.route('/', methods=['GET', 'POST'])
def index():
    chart = None
    symbols = load_symbols()

    if request.method == "POST":
        sym = request.form.get("symbol")
        t = request.form.get("time_series")
        ct = request.form.get("chart_type")
        sd = request.form.get("start_date")
        ed = request.form.get("end_date")

        try:
            fn = p3.function_for(t)
            data = p3.fetch_data(sym, fn)
            if not data:
                chart = "<p>Error fetching API data.</p>"
            else:
                rows = p3.parse_close_series(data, fn)
                rows = p3.filter_range(rows, p3.to_date(sd), p3.to_date(ed))
                chart = p3.make_chart(sym, t, ct, rows)
            
        except Exception as e:
            chart = f"<p>Error: {e}</p>"


    return render_template('index.html', chart=chart, symbols=symbols)

if __name__ == '__main__':
    app.run(host="0.0.0.0")
