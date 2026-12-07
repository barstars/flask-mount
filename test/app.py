from flask import Blueprint

bp = Blueprint("test", __name__)

@bp.route("/")
def index():
	return "This Test"

if __name__ == '__main__':
	from flask import Flask

	app = Flask(__name__)

	app.register_blueprint(bp)
	app.run()