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

# Новая страница с генератором
@app.route('/password', methods=['GET', 'POST'])
def password():
    generated_password = None
    
    # Если пользователь нажал кнопку (отправил форму)
    if request.method == 'POST':
        # Получаем длину пароля из формы
        length = int(request.form.get('length', 16))
        
        # Набор символов для пароля (буквы верхний/нижний регистр + цифры)
        characters = string.ascii_letters + string.digits + "!@#$%^&*"
        
        # Генерируем пароль нужной длины
        generated_password = ''.join(random.choice(characters) for i in range(length))
        
    # Отправляем страницу, передавая ей сгенерированный пароль (если он есть)
    return render_template('password.html', password=generated_password)

if __name__ == '__main__':
    app.run(debug=True)
