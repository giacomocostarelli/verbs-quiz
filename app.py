from flask import Flask, render_template, jsonify, request
import csv
import random
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'passato-remoto-quiz'

# Carica i dati dal CSV
def load_data():
    data = []
    csv_path = os.path.join(os.path.dirname(__file__), 'verbi_passato_remoto.csv')
    with open(csv_path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            verbo = row["verbo"]
            for pronome in ["io", "tu", "lui/lei", "noi", "voi", "loro"]:
                risposta = row[pronome].split("/")[0].strip()
                data.append({
                    "verbo": verbo,
                    "pronome": pronome,
                    "risposta": risposta
                })
    return data

# Carica i dati una volta all'avvio
quiz_data = load_data()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/quiz', methods=['POST'])
def get_quiz():
    """Ritorna 15 domande casuali"""
    questions = random.sample(quiz_data, 15)
    return jsonify(questions)

@app.route('/api/check', methods=['POST'])
def check_answer():
    """Verifica la risposta"""
    data = request.json
    user_answer = data.get('answer', '').strip().lower()
    correct_answer = data.get('correct', '').lower()
    
    is_correct = user_answer == correct_answer
    return jsonify({
        'correct': is_correct,
        'correct_answer': correct_answer
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
