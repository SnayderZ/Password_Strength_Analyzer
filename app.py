from flask import Flask, render_template, request
from utils.password_utils import analyze_password, generate_strong_password

app = Flask(__name__, template_folder='templates', static_folder='static')

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    generated_password = None
    if request.method == 'POST':
        if 'check' in request.form:
            password = request.form['password']
            result = analyze_password(password)
        elif 'generate' in request.form:
            generated_password = generate_strong_password()
    return render_template('index.html', result=result, generated_password=generated_password)

if __name__ == '__main__':
    app.run(debug=True)
