from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS #Cross-Origin-Request : allows the frontend to communicate with the backend

app = Flask(__name__)
CORS(app) 

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///mydatabase.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)