from flask import Flask, request

app = Flask(__name__)

@app.route('/generate', methods=['POST'])
def generate():
    text = request.get_data(as_text=True)

    # contoh hasil video
    return "https://samplelib.com/lib/preview/mp4/sample-5s.mp4"

app.run(host='0.0.0.0', port=10000)
