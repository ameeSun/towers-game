#python -m flask run

from flask import Flask, jsonify, request, render_template
import os, sys
import time
import json

fpath = os.path.join(os.path.dirname(__file__), 'helpers')
sys.path.append(fpath)
from helpers import Towers
from helpers import TowersHelper

my_game = Towers.Towers()
helper = TowersHelper.TowersHelper(my_game.size)

app = Flask(__name__, static_url_path='', static_folder='static')

# http://127.0.0.1:5000
@app.route('/')
def login():
    # index.html is dynamically generated i.e. the footer component is added
    return render_template('index.html', title=my_game.title)

# http://127.0.0.1:5000/board
@app.route('/board')
def board():
    board = str(my_game)
    return board #everything you return is a str

# http://127.0.0.1:5000/board_json
@app.route('/board_json')
def board_json():
    board = my_game.board
    return jsonify(board) # sets the mimetype to json-formatted str
                          # useful for sending data separate from HTML

# http://127.0.0.1:5000/game?username=Dave&board_size=4
@app.route('/game')
def game():
    username = request.args.get('username')
    size = int(request.args.get('board_size'))
    difficulty = request.args.get('difficulty')

    my_game.create_board(size, difficulty, username)

    template_info = {
        "username": username,
        "title": my_game.title,
        "board_str": my_game.html(),
        "board_id": my_game.id
    }

    my_game.id += 1

    return render_template('game.html', info=template_info)

# http://127.0.0.1:5000/solve/<id>
@app.route('/solve/<id>', methods=['POST'])
def process_results(id):
    data = request.json
    print("Received JSON:", data)

    for id, val in data.items():
        row, col = id.split("_")
        my_game.placed_numbers[int(row)][int(col)] = int(val) if val != '' else 0

    if my_game.game_over():
        return {"result": "You Won!"}
    else:
        return {"result": "Keep Going!"}

@app.route('/hint', methods=['POST'])
def hint():
    result = helper.get_hint(my_game.placed_numbers)
    if result is None:
        return "No hint available"
    (i, j), value = result
    return f"Hint - Row: {i}, Col: {j}, Value: {value}"

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(debug=True, port=port)
