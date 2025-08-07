from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "欢迎使用自动部署的 Flask API！"

@app.route("/api/parse", methods=["POST"])
def parse():
    data = request.json
    return jsonify({"message": "收到中文页面数据", "data": data})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
