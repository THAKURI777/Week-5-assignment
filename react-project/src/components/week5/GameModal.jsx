
function GameModal({
  gameStatus,
  solutionWord,
  onRestart
}) {

  const won = gameStatus === "WON";

  return (
    <div className="modal-overlay">

      <div className="modal">

        <h2>
          {won ? "Congratulations!" : "Game Over!"}
        </h2>

        <p>
          {won
            ? "You guessed the correct word!"
            : "You used all 6 attempts."}
        </p>

        <p>
          The correct word was:
          <strong> {solutionWord}</strong>
        </p>

        <button
          type="button"
          onClick={onRestart}
        >
          Play Again
        </button>

      </div>

    </div>
  );
}

export default GameModal;
