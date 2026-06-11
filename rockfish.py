# rockfish.py
import chess

PIECE_VALUES = {
    chess.PAWN: 100,
    chess.KNIGHT: 320,
    chess.BISHOP: 330,
    chess.ROOK: 500,
    chess.QUEEN: 900,
    chess.KING: 0,
}

CENTER = [
    chess.D4,
    chess.E4,
    chess.D5,
    chess.E5
]

def evaluate(board):
    if board.is_checkmate():
        return -99999 if board.turn else 99999

    if board.is_stalemate():
        return 0

    score = 0

    # Material
    for piece_type, value in PIECE_VALUES.items():
        score += len(board.pieces(piece_type, chess.WHITE)) * value
        score -= len(board.pieces(piece_type, chess.BLACK)) * value

    # Center control
    for sq in CENTER:
        attackers_w = len(board.attackers(chess.WHITE, sq))
        attackers_b = len(board.attackers(chess.BLACK, sq))
        score += 5 * attackers_w
        score -= 5 * attackers_b

    return score


def minimax(board, depth, maximizing):
    if depth == 0 or board.is_game_over():
        return evaluate(board), None

    best_move = None

    if maximizing:
        best_score = -10**9

        for move in board.legal_moves:
            board.push(move)

            score, _ = minimax(board, depth - 1, False)

            board.pop()

            if score > best_score:
                best_score = score
                best_move = move

        return best_score, best_move

    else:
        best_score = 10**9

        for move in board.legal_moves:
            board.push(move)

            score, _ = minimax(board, depth - 1, True)

            board.pop()

            if score < best_score:
                best_score = score
                best_move = move

        return best_score, best_move


def best_move(board, depth=2):
    _, move = minimax(
        board,
        depth,
        board.turn == chess.WHITE
    )
    return move


if __name__ == "__main__":
    board = chess.Board()

    while not board.is_game_over():
        print(board)
        print()

        move = best_move(board, 2)

        print("Engine:", move)
        board.push(move)