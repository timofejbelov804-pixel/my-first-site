from flask import Flask, render_template, request, session
import random
import string

app = Flask(__name__)
# Секретный ключ нужен для работы игры (чтобы сервер запоминал число)
app.secret_key = 'super_secret_key_12345'

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/password', methods=['GET', 'POST'])
def password():
    generated_password = ""
    
    if request.method == 'POST':
        length_str = request.form.get('length', '16')
        
        if not length_str:
            length = 16
        else:
            length = int(length_str)
            
        if length < 6: length = 6
        if length > 64: length = 64
            
        characters = string.ascii_letters + string.digits + "!@#$%^&*"
        generated_password = ''.join(random.choice(characters) for i in range(length))
        
    return render_template('password.html', password=generated_password)

# --- ИГРА "УГАДАЙ ЧИСЛО" ---
@app.route('/game', methods=['GET', 'POST'])
def game():
    message = ""
    is_win = False
    
    # Если пользователь зашел впервые, загадываем число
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
                # Очищаем сессию, чтобы в следующий раз загадать новое число
                session.pop('secret_number', None)
                session.pop('attempts', None)
        except ValueError:
            message = "Введи нормальное число!"

    return render_template('game.html', message=message, is_win=is_win, attempts=session.get('attempts', 0))
# --- ГЕНЕРАТОР НИКНЕЙМОВ ---
@app.route('/nickname', methods=['GET', 'POST'])
def nickname():
    generated_nick = ""
    
    if request.method == 'POST':
        style = request.form.get('style', 'fantasy')
        
        # Списки слов для разных стилей
        adjectives = {
            'fantasy': ['Темный', 'Огненный', 'Ледяной', 'Древний', 'Магический', 'Кровавый', 'Серебряный', 'Проклятый'],
            'space': ['Космический', 'Звездный', 'Лунный', 'Туманный', 'Сверхновый', 'Галактический', 'Метеоритный'],
            'hacker': ['Цифровой', 'Теневой', 'Нулевой', 'Бинарный', 'Анонимный', 'Кибер', 'Скрытый', 'Хакерский']
        }
        
        nouns = {
            'fantasy': ['Рыцарь', 'Дракон', 'Маг', 'Волк', 'Орк', 'Эльф', 'Вампир', 'Клинок', 'Титан'],
            'space': ['Странник', 'Пилот', 'Астронавт', 'Комета', 'Спутник', 'Марсоход', 'Пришелец', 'Космонавт'],
            'hacker': ['Код', 'Ноль', 'Вирус', 'Питон', 'Скрипт', 'Файрвол', 'Хакер', 'Аноним', 'Терминал']
        }
        
        # Выбираем случайное прилагательное и существительное
        adj = random.choice(adjectives.get(style, adjectives['fantasy']))
        noun = random.choice(nouns.get(style, nouns['fantasy']))
        
        # Иногда добавляем число в конец для уникальности
        number = random.randint(1, 99)
        
        generated_nick = f"{adj}{noun}{number}"

    return render_template('nickname.html', nickname=generated_nick)
if __name__ == '__main__':
    app.run(debug=True)
