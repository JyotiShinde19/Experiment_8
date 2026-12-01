from flask import flask
import os

app = Flask(_name_)

@app.route('/')
def home():
	return "<h1>Hello from render!</h1><p>Experiment 8 - Cloud Computing</p>"

if _name_ == '_main_':
	port = int(os.environ.get("PORT",5000))
	app.run(host='0.0.0.0',port=port)