
import Row from "./Row";

function GameBoard({
  pastGuesses,
  currentGuess,
  solutionWord
}) {
  return (
    <div className="game-board">

      {Array.from({ length: 6 }).map((_, index) => {

        const isPastGuess = index < pastGuesses.length;
        const isCurrentRow = index === pastGuesses.length;

        const guess = isPastGuess
          ? pastGuesses[index]
          : isCurrentRow
          ? currentGuess
          : "";

        return (
          <Row
            key={index}
            guess={guess}
            solutionWord={solutionWord}
            submitted={isPastGuess}
          />
        );
      })}

    </div>
  );
}

export default GameBoard;
