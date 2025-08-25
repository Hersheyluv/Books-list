from flask import Flask, jsonify
from database import db
from routes.book_routes import book_bp
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

@app.route('/')
def home():
    return jsonify({"message": "Welcome to the Books API!"})

app.register_blueprint(book_bp)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)