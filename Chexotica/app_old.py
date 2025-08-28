from flask import Flask, render_template, request, jsonify
import chess
from stockfish import Stockfish

app = Flask(__name__)
board = chess.Board()
stockfish = Stockfish(path="stockfish.exe")  # or stockfish.exe on Windows

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/move', methods=['POST'])
def move():
    user_move = request.json['move']
    try:
        board.push_san(user_move)
    except:
        return jsonify({'error': 'Invalid move'})

    stockfish.set_fen_position(board.fen())
    best_move = stockfish.get_best_move()
    if best_move:
        board.push_uci(best_move)
    return jsonify({'fen': board.fen()})

@app.route('/reset', methods=['POST'])
def reset():
    global board
    board = chess.Board()
    return jsonify({'fen': board.fen()})

if __name__ == '__main__':
    app.run(debug=False)
