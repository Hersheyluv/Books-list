from flask import jsonify, request 
from flask_restful import Resource 
from database import db 
from models.book import Book 

class BookList(Resource):
    def get(self):
        books = Book.query.all()
        results = [{'id': book.id, 'title': book.title, 'author': book.author} for book in books]
        return jsonify(results)

    def post(self):
        data = request.get_json()
        new_book = Book(title=data['title'], author=data['author'])
        db.session.add(new_book)
        db.session.commit()
        return jsonify({
            "message": "Book added successfully!",
            "id": new_book.id
        }), 201


class BookResource(Resource):
    def get(self, book_id):
        book = Book.query.get_or_404(book_id)
        return jsonify({
            'id': book.id,
            'title': book.title,
            'author': book.author
        })

    def put(self, book_id):
        book = Book.query.get_or_404(book_id)
        data = request.get_json()
        book.title = data.get('title', book.title)
        book.author = data.get('author', book.author)
        db.session.commit()
        return jsonify({
            "message": "Book updated successfully!",
            "id": book.id
        })

    def delete(self, book_id):
        book = Book.query.get_or_404(book_id)
        db.session.delete(book)
        db.session.commit()
        return '', 204