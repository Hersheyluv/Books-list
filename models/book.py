from database import db

class Book(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    title = db.Column(db.String(150), nullable = False)
    author = db.Column(db.String(100), nullable = False)

    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __repr__(self):
        return f'<Book {self.title} by {self.author}>'