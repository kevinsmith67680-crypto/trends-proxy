from flask import Flask, request, jsonify
from pytrends.request import TrendReq
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/trends")
def trends():
    keywords = request.args.getlist("kw")
    geo = request.args.get("geo", "US")
    if not keywords:
        return jsonify({"error": "No keywords provided"}), 400
    try:
        pytrends = TrendReq(hl="en-US", tz=0)
        pytrends.build_payload(keywords[:5], geo=geo, timeframe="today 3-m")
        df = pytrends.interest_over_time()
        if df.empty:
            return jsonify({"data": {}})
        result = {}
        for kw in keywords[:5]:
            if kw in df.columns:
                result[kw] = df[kw].tolist()
        return jsonify({"data": result})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
