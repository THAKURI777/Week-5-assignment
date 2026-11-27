
import Tile from "./Tile";
import { evaluateGuess } from "./gameLogic";

function Row({ guess, solutionWord, submitted }) {

  const results = submitted
    ? evaluateGuess(guess, solutionWord)
    : [];

  return (
    <div className="row">

      {Array.from({ length: 5 }).map((_, index) => {

        const letter = guess[index] || "";

        const status = submitted
          ? results[index]
          : "";

        return (
          <Tile
            key={index}
            letter={letter}
            status={status}
          />
        );
      })}

    </div>
  );
}

export default Row;
