from flask import Flask, render_template, request
import random
import string

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/settings')
def settings():
    return render_template('settings.html')

@app.route('/password', methods=['GET', 'POST'])
def password():
    generated_password = ""
    
    if request.method == 'POST':
        length_str = request.form.get('length', '16')
        
        # Если поле пустое, ставим 16
        if not length_str:
            length = 16
        else:
            length = int(length_str)
            
        # Ограничиваем длину от 6 до 64
        if length < 6: length = 6
        if length > 64: length = 64
            
        characters = string.ascii_letters + string.digits + "!@#$%^&*"
        generated_password = ''.join(random.choice(characters) for i in range(length))
        
    return render_template('password.html', password=generated_password)

if __name__ == '__main__':
    app.run(debug=True)
