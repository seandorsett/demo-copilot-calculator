from flask import Flask, render_template, request, jsonify
import math

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/calculate', methods=['POST'])
def calculate():
    try:
        data = request.get_json()
        operation = data['operation']
        
        # Operations that require two numbers
        if operation in ['add', 'subtract', 'multiply', 'divide', 'power', 'mod']:
            num1 = float(data['num1'])
            num2 = float(data['num2'])
            
            if operation == 'add':
                result = num1 + num2
            elif operation == 'subtract':
                result = num1 - num2
            elif operation == 'multiply':
                result = num1 * num2
            elif operation == 'divide':
                if num2 == 0:
                    return jsonify({'error': 'Cannot divide by zero'}), 400
                result = num1 / num2
            elif operation == 'power':
                result = math.pow(num1, num2)
            elif operation == 'mod':
                if num2 == 0:
                    return jsonify({'error': 'Cannot modulo by zero'}), 400
                result = num1 % num2
        
        # Operations that require only one number (num1)
        elif operation in ['sqrt', 'sin', 'cos', 'tan', 'log', 'ln', 'factorial', 'abs', 'negate']:
            num1 = float(data['num1'])
            
            if operation == 'sqrt':
                if num1 < 0:
                    return jsonify({'error': 'Cannot calculate square root of negative number'}), 400
                result = math.sqrt(num1)
            elif operation == 'sin':
                result = math.sin(math.radians(num1))
            elif operation == 'cos':
                result = math.cos(math.radians(num1))
            elif operation == 'tan':
                result = math.tan(math.radians(num1))
            elif operation == 'log':
                if num1 <= 0:
                    return jsonify({'error': 'Cannot calculate log of non-positive number'}), 400
                result = math.log10(num1)
            elif operation == 'ln':
                if num1 <= 0:
                    return jsonify({'error': 'Cannot calculate ln of non-positive number'}), 400
                result = math.log(num1)
            elif operation == 'factorial':
                if num1 < 0 or num1 != int(num1):
                    return jsonify({'error': 'Factorial requires non-negative integer'}), 400
                result = math.factorial(int(num1))
            elif operation == 'abs':
                result = abs(num1)
            elif operation == 'negate':
                result = -num1
        else:
            return jsonify({'error': 'Invalid operation'}), 400
        
        return jsonify({'result': result})
    except (KeyError, ValueError) as e:
        return jsonify({'error': 'Invalid input'}), 400
    except OverflowError:
        return jsonify({'error': 'Result too large'}), 400

if __name__ == '__main__':
    app.run(debug=True)
