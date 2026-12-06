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
    # --- НОВАЯ ИГРА ---
@app.route('/game', methods=['GET', 'POST'])
def game():
    message = ""
    is_win = False
    
    if 'secret_number' not in session:
        session['secret_number'] = random.randint(1, 100)
        session['attempts'] = 0

    if request.method == 'POST':
        try:
            guess = int(request.form.get('guess', 0))
            session['attempts'] += 1
            secret = session['secret_number']
            
            if guess < secret:
                message = "📉 Мое число больше!"
            elif guess > secret:
                message = "📈 Мое число меньше!"
            else:
                is_win = True
                message = f"🎉 Победа! Ты угадал число {secret} за {session['attempts']} попыток!"
                session.pop('secret_number', None)
                session.pop('attempts', None)
        except ValueError:
            message = "Введи нормальное число!"

    return render_template('game.html', message=message, is_win=is_win, attempts=session.get('attempts', 0))

if __name__ == '__main__':
    app.run(debug=True)
