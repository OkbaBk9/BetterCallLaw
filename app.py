from flask import Flask, render_template, request, jsonify
from inference_engine import InferenceEngine
from legal_scraper import LegalScraper
import os

app = Flask(__name__, static_folder='static', template_folder='templates')
engine = InferenceEngine('rules.json')
scraper = LegalScraper()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.json
    user_inputs = {}
    for key, value in data.items():
        if key in ['consideration_value', 'youngest_party_age']:
            try:
                user_inputs[key] = float(value)
            except:
                user_inputs[key] = 0.0
        else:
            user_inputs[key] = value
    
    verdict, reasoning_chain, matched_rule = engine.infer(user_inputs)
    
    return jsonify({
        'verdict': verdict,
        'reasoning_chain': reasoning_chain,
        'rule_name': matched_rule.get('rule_name', 'No Rule') if matched_rule else 'No Rule',
        'precedent': matched_rule.get('precedent', 'None') if matched_rule else 'None'
    })

@app.route('/search_case', methods=['POST'])
def search_case():
    data = request.json
    case_name = data.get('case', '')
    if case_name and case_name != 'None':
        scraper.search_case(case_name, open_browser=False)
        return jsonify({'status': 'success'})
    return jsonify({'status': 'no_case'})

if __name__ == '__main__':
    app.run(debug=False)
    app.run(port=5000, debug=False)
