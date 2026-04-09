import spacy
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Load English model
nlp = spacy.load("en_core_web_sm")

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.get_json()
    text = data.get('text', '')
    
    if not text:
        return jsonify({'error': 'No text provided'}), 400

    doc = nlp(text)
    
    # Process text
    results = []
    stats = {'NOUN': 0, 'VERB': 0, 'ADJ': 0, 'ADV': 0}
    
    for token in doc:
        results.append({
            'word': token.text,
            'pos': token.pos_
        })
        if token.pos_ in stats:
            stats[token.pos_] += 1
            
    return jsonify({
        'tokens': results,
        'stats': stats
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)