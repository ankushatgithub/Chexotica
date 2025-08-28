from flask import Flask, request, jsonify, render_template
import chess
import chess.engine

app = Flask(__name__)

# Initialize a global board
board = chess.Board()

# Initialize Stockfish engine (adjust path as needed)
engine = chess.engine.SimpleEngine.popen_uci("stockfish.exe")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/move', methods=['POST'])
def move():
    global board
    data = request.get_json()
    move_uci = data.get('move')

    try:
        move = chess.Move.from_uci(move_uci)
        if move in board.legal_moves:
            board.push(move)

            # Let Stockfish make a move after player
            result = engine.play(board, chess.engine.Limit(time=0.1))
            board.push(result.move)

            return jsonify({'fen': board.fen()})
        else:
            return jsonify({'error': 'Illegal move'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/reset', methods=['POST'])
def reset():
    global board
    board.reset()
    return jsonify({'fen': board.fen()})

if __name__ == '__main__':
    app.run(debug=False)
