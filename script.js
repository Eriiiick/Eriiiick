const boardElement = document.getElementById('board');
const statusElement = document.getElementById('status');
const restartButton = document.getElementById('restart');

const PLAYER = '🐱';
const AI = '🐶';
let board;
let currentPlayer;

function init() {
  board = Array(9).fill(null);
  currentPlayer = PLAYER;
  statusElement.textContent = "Your turn!";
  boardElement.innerHTML = '';
  for (let i = 0; i < 9; i++) {
    const cell = document.createElement('div');
    cell.className = 'cell';
    cell.dataset.index = i;
    cell.addEventListener('click', onCellClick, { once: true });
    boardElement.appendChild(cell);
  }
}

function onCellClick(e) {
  const index = e.target.dataset.index;
  if (board[index] || checkWinner(board)) return;
  makeMove(index, PLAYER);
  if (!checkWinner(board)) {
    aiMove();
  }
}

function makeMove(index, player) {
  board[index] = player;
  const cell = boardElement.children[index];
  cell.textContent = player;
  if (checkWinner(board)) {
    statusElement.textContent = player === PLAYER ? 'You win!' : 'Dog wins!';
    if (player === PLAYER) {
      confetti({ particleCount: 100, spread: 70, origin: { y: 0.6 } });
    }
    endGame();
  } else if (board.every(Boolean)) {
    statusElement.textContent = "It's a draw";
    endGame();
  } else {
    currentPlayer = player === PLAYER ? AI : PLAYER;
    statusElement.textContent = currentPlayer === PLAYER ? 'Your turn!' : 'Dog thinking...';
  }
}

function aiMove() {
  statusElement.textContent = 'Dog thinking...';
  setTimeout(() => {
    const available = board
      .map((v, i) => (v === null ? i : null))
      .filter(v => v !== null);
    const index = available[Math.floor(Math.random() * available.length)];
    makeMove(index, AI);
  }, 500);
}

function checkWinner(b) {
  const lines = [
    [0, 1, 2],
    [3, 4, 5],
    [6, 7, 8],
    [0, 3, 6],
    [1, 4, 7],
    [2, 5, 8],
    [0, 4, 8],
    [2, 4, 6],
  ];
  for (const [a, b1, c] of lines) {
    if (b[a] && b[a] === b[b1] && b[a] === b[c]) {
      return b[a];
    }
  }
  return null;
}

function endGame() {
  Array.from(boardElement.children).forEach(cell => {
    cell.removeEventListener('click', onCellClick);
  });
}

restartButton.addEventListener('click', init);

init();
