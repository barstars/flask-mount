import json

def blueprints_json():
	with open("blueprints/blueprints.json", "r") as f:
		return json.load(f)