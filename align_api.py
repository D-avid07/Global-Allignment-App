from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/align', methods=['POST'])
def noodle():
    alpha = request.json['seq1']
    beta = request.json['seq2']

    score = 0

    for x, y in zip(alpha, beta):
        if x == y:
            score += 1
        else:
            score -= 1

    return jsonify({"score": score})

if __name__ == '__main__':
    app.run(debug=True)