import os

basepath = os.path.abspath(os.path.dirname(__file__))

class Config:
    SQLALCHEMY_DATABASE_URI ='sqlite:///' + os.path.join(basepath, 'books.db')
    SQL_ALCHEMY_TRACK_MODIFICATIONS = False