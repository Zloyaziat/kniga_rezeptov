from app import db

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), index=True, unique=True)
    email = db.Column(db.String(120), index=True, unique=True)
    password_hash = db.Column(db.String(128))
    recipes = db.relationship('Recipe', backref='author', lazy=True)
    def __repr__(self):
        return f'<User {self.username}>'
    
class Recipe(db.Model):  
    id          = db.Column(db.Integer, primary_key=True)
    title       = db.Column(db.String(100), index=True)
    meal        = db.Column(db.String(15))
    description = db.Column(db.Text)
    difficulty  = db.Column(db.String(15))
    ingredients = db.Column(db.Text)  # храним как JSON-строку '["мука","яйцо"]'
    amounts     = db.Column(db.Text)  # '["200г","2 шт"]'
    steps       = db.Column(db.Text)  # '["шаг 1","шаг 2"]'
    main_photo  = db.Column(db.String(300))   # 'uploads/photo.jpg'
    step_photos = db.Column(db.Text)          # '["uploads/s1.jpg","uploads/s2.jpg"]'
    # Связь с пользователем
    user_id     = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)

    def __repr__(self):
        return f'<Recipe {self.title}>'