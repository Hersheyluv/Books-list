from flask import Blueprint
from flask_restful import Api
from resources.book_resources import BookList, BookResource

book_bp = Blueprint('book_bp', __name__)
api = Api(book_bp)


api.add_resource(BookList, '/books')
api.add_resource(BookResource, '/books/<int:book_id>')