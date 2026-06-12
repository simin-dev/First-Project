from flask import Flask, jsonify
from flask_cors import CORS
import requests
from datetime import datetime

app = Flask(__name__)
CORS(app)

@app.route('/usd-price')
def get_usd_price():
    try:
        url = "https://www.tgju.org/?act=sanarateservice&client=tgju&noview&type=json"
        response = requests.get(url)
        data = response.json()

        price_str = data['sana_buy_usd']['price']
        price_int = int(price_str.replace(',', ''))

        now = datetime.now()
        datetime_str = now.strftime("%Y/%m/%d %H:%M:%S")

        return jsonify({
            "usd_price_toman": price_int,
            "datetime": datetime_str
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5050)
