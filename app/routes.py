from flask import render_template, flash, redirect, url_for, request
from app import app,db
# from app.forms import LoginForm
import json
from werkzeug.utils import secure_filename
import os
from app.models import User,Recipe

labels = {'breakfast': 'Завтрак', 'lunch': 'Обед', 'dinner': 'Ужин'}

@app.route('/')
@app.route('/index')
def index():
    page = request.args.get('page', 1, type=int)
    recipes = Recipe.query.paginate(page=page, per_page=1)
    return render_template('index.html',title='Главная страница', recipes=recipes)

@app.route('/eat_for')
def eat_for():
    time_eat : str = request.args.get('meal')
    page = request.args.get('page',1,type=int)
    recipes = Recipe.query.filter_by(meal=time_eat).paginate(page=page, per_page=1)
    return render_template('for_eat.html', title=f'Рецепты на {labels[time_eat]}', eat_for=labels[time_eat],
                           recipes=recipes, meal=time_eat)

@app.route('/create_post', methods=['GET', 'POST'])
def create_post():
    if request.method == 'POST':
        title = request.form.get('title')
        meal = request.form.get('meal')        # breakfast / lunch / dinner
        description = request.form.get('description') 
        difficulty = request.form.get('difficulty')  # easy / medium / hard
        ingredients = request.form.getlist('ingredients[]')
        amounts = request.form.getlist('amounts[]')
        steps = request.form.getlist('steps[]')
        main_photo  = request.files.get('main_photo')
        step_photos = request.files.getlist('step_photos[]')
        
        main_photo_path = None
        if main_photo and main_photo.filename:
            filename = secure_filename(main_photo.filename)
            main_photo.save(os.path.join('app/static/uploads/main', filename))
            main_photo_path = f'uploads/main/{filename}'
        # Сохраняем фото шаговs
        step_photos_paths = []
        for photo in step_photos:
            if photo and photo.filename:
                filename = secure_filename(photo.filename)
                photo.save(os.path.join('app/static/uploads/steps', filename))
                step_photos_paths.append(f'uploads/steps/{filename}')

        # Запись в БД
        recipe = Recipe(
            title       = title,
            meal        = meal,
            description = description,
            difficulty  = difficulty,
            ingredients = json.dumps(ingredients, ensure_ascii=False),
            amounts     = json.dumps(amounts, ensure_ascii=False),
            steps       = json.dumps(steps, ensure_ascii=False),
            main_photo  = main_photo_path,
            step_photos = json.dumps(step_photos_paths, ensure_ascii=False),
            user_id     = 1  # потом заменишь на ID из сессии
        )
        db.session.add(recipe)
        db.session.commit()
        
        return redirect(url_for('index'))
    return render_template('create_recipe.html')

