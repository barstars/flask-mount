import get_blueprints

from flask import Flask
import importlib

app = Flask(__name__)

blueprints_json = get_blueprints.blueprints_json()

for bp_json in blueprints_json:
	bp_name = bp_json["name"]
	bp_url_prefix = bp_json.get("url_prefix")
	bp_module = importlib.import_module(bp_name)

	app.register_blueprint(bp_module.bp, url_prefix=bp_url_prefix)

if __name__ == '__main__':
	app.run()