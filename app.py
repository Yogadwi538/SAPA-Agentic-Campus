from flask import Flask, render_template, request, jsonify
from agent import answer

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16384

@app.get('/')
def home():
    return render_template('index.html')

@app.get('/chat')
def chat():
    return render_template('chat.html')

@app.post('/api/chat')
def api_chat():
    data = request.get_json(silent=True)
    question = data.get('message') if isinstance(data, dict) else None
    if not isinstance(question, str) or not question.strip() or len(question) > 1000:
        return jsonify(error='Masukkan pertanyaan antara 1 dan 1000 karakter.'), 400
    try:
        return jsonify(answer(question))
    except FileNotFoundError as exc:
        return jsonify(error=str(exc)), 503
    except Exception:
        app.logger.exception('Inference failed')
        return jsonify(error='Model gagal dijalankan. Periksa terminal VS Code dan folder model.'), 503

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=8000, debug=False)
