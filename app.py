from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/calcular', methods=['POST'])
def calcular():
    data = request.get_json()
    try:
        num1 = float(data.get('num1'))
        num2 = float(data.get('num2'))
        operacao = data.get('operacao')
        
        resultado = 0
        if operacao == 'soma':
            resultado = num1 + num2
        elif operacao == 'subtracao':
            resultado = num1 - num2
        elif operacao == 'multiplicacao':
            resultado = num1 * num2
        elif operacao == 'divisao':
            if num2 == 0:
                return jsonify({'error': 'Divisão por zero!'}), 400
            resultado = num1 / num2
        else:
            return jsonify({'error': 'Operação inválida!'}), 400
            
        return jsonify({'resultado': resultado})
        
    except (ValueError, TypeError):
        return jsonify({'error': 'Valores inválidos!'}), 400

if __name__ == '__main__':
    app.run(debug=True)
