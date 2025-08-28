var board = Chessboard('board', {
  draggable: true,
  position: 'start',
  onDrop: onDrop
});

function onDrop(source, target, piece, newPos, oldPos, orientation) {
  let move = source + target;
  $.ajax({
    type: "POST",
    url: "/move",
    contentType: "application/json",
    data: JSON.stringify({ move: move }),
    success: function (res) {
      if (res.fen) {
        board.position(res.fen);
      } else {
        alert("Invalid move");
      }
    }
  });
}

function resetGame() {
  $.post("/reset", function(res) {
    board.position(res.fen);
  });
}
