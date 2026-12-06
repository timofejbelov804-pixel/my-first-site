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

# --- ГЕНЕРАТОР ПАРОЛЕЙ ---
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

# --- КОПИЛКА МЕЧТЫ ---
@app.route('/savings', methods=['GET', 'POST'])
def savings():
    goal = 0
    current = 0
    percent = 0
    message = ""
    is_complete = False

    if request.method == 'POST':
        try:
            goal = float(request.form.get('goal', 0))
            current = float(request.form.get('current', 0))
            
            if goal > 0:
                percent = (current / goal) * 100
                if percent > 100:
                    percent = 100
                
                if current >= goal:
                    message = "🎉 Поздравляю! Вы накопили на свою мечту!"
                    is_complete = True
                else:
                    message = f"Вам осталось накопить: {goal - current:.2f} руб."
            else:
                message = "Цель должна быть больше нуля."
        except ValueError:
            message = "Пожалуйста, введите числа."

    return render_template('savings.html', goal=goal, current=current, percent=round(percent, 1), message=message, is_complete=is_complete)

# --- ГЕНЕРАТОР НИКНЕЙМОВ ---
@app.route('/nickname', methods=['GET', 'POST'])
def nickname():
    generated_nick = ""
    
    if request.method == 'POST':
        style = request.form.get('style', 'fantasy')
        lang = request.form.get('lang', 'ru')
        
        # Русский язык
        adjectives_ru = {
            'fantasy': ['Темный', 'Огненный', 'Ледяной', 'Древний', 'Магический', 'Кровавый', 'Серебряный', 'Проклятый'],
            'space': ['Космический', 'Звездный', 'Лунный', 'Туманный', 'Сверхновый', 'Галактический', 'Метеоритный'],
            'hacker': ['Цифровой', 'Теневой', 'Нулевой', 'Бинарный', 'Анонимный', 'Кибер', 'Скрытый', 'Хакерский']
        }
        nouns_ru = {
            'fantasy': ['Рыцарь', 'Дракон', 'Маг', 'Волк', 'Орк', 'Эльф', 'Вампир', 'Клинок', 'Титан'],
            'space': ['Странник', 'Пилот', 'Астронавт', 'Комета', 'Спутник', 'Марсоход', 'Пришелец', 'Космонавт'],
            'hacker': ['Код', 'Ноль', 'Вирус', 'Питон', 'Скрипт', 'Файрвол', 'Хакер', 'Аноним', 'Терминал']
        }

        # Английский язык
        adjectives_en = {
            'fantasy': ['Dark', 'Fire', 'Ice', 'Ancient', 'Magic', 'Blood', 'Silver', 'Cursed', 'Shadow'],
            'space': ['Cosmic', 'Star', 'Lunar', 'Nebula', 'Supernova', 'Galactic', 'Meteor', 'Astro'],
            'hacker': ['Cyber', 'Shadow', 'Zero', 'Binary', 'Anonymous', 'Dark', 'Hidden', 'Hacker']
        }
        nouns_en = {
            'fantasy': ['Knight', 'Dragon', 'Mage', 'Wolf', 'Orc', 'Elf', 'Vampire', 'Blade', 'Titan'],
            'space': ['Wanderer', 'Pilot', 'Astronaut', 'Comet', 'Satellite', 'Rover', 'Alien', 'Cosmonaut'],
            'hacker': ['Code', 'Zero', 'Virus', 'Python', 'Script', 'Firewall', 'Hacker', 'Anon', 'Terminal']
        }
        
        if lang == 'en':
            adj = random.choice(adjectives_en.get(style, adjectives_en['fantasy']))
            noun = random.choice(nouns_en.get(style, nouns_en['fantasy']))
        else:
            adj = random.choice(adjectives_ru.get(style, adjectives_ru['fantasy']))
            noun = random.choice(nouns_ru.get(style, nouns_ru['fantasy']))
        
        space = ' ' if lang == 'en' else ''
        number = random.randint(1, 99)
        generated_nick = f"{adj}{space}{noun}{number}"

    return render_template('nickname.html', nickname=generated_nick)

if __name__ == '__main__':
    app.run(debug=True)
