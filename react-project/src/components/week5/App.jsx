
import { useState, useEffect, useCallback } from "react";
import GameBoard from "./GameBoard";
import Keyboard from "./Keyboard";
import GameModal from "./GameModal";
import { getKeyStatuses } from "./gameLogic";
import "./Wordle.css";

const SOLUTION_WORD = "SMILE";

function App() {
  const [solutionWord] = useState(SOLUTION_WORD);
  const [currentGuess, setCurrentGuess] = useState("");
  const [pastGuesses, setPastGuesses] = useState([]);
  const [gameStatus, setGameStatus] = useState("IN_PROGRESS");
  const [message, setMessage] = useState("");

  // Handle keyboard input
  const handleInput = useCallback((key) => {
    if (gameStatus !== "IN_PROGRESS") return;

    // Accept letters A-Z
    if (/^[a-zA-Z]$/.test(key)) {
      setCurrentGuess((previous) =>
        previous.length < 5
          ? previous + key.toUpperCase()
          : previous
      );

      setMessage("");
      return;
    }

    // Backspace
    if (key === "Backspace") {
      setCurrentGuess((previous) =>
        previous.slice(0, -1)
      );

      setMessage("");
      return;
    }

    // Enter
    if (key === "Enter") {
      if (currentGuess.length !== 5) {
        setMessage("Please enter a 5-letter word!");
        return;
      }

      const newGuesses = [
        ...pastGuesses,
        currentGuess
      ];

      setPastGuesses(newGuesses);
      setCurrentGuess("");
      setMessage("");

      if (currentGuess === solutionWord) {
        setGameStatus("WON");
      } else if (newGuesses.length === 6) {
        setGameStatus("LOST");
      }
    }
  }, [
    currentGuess,
    pastGuesses,
    solutionWord,
    gameStatus
  ]);

  // Physical keyboard
  useEffect(() => {
    function handleKeyDown(event) {
      if (
        event.key === "Enter" ||
        event.key === "Backspace" ||
        /^[a-zA-Z]$/.test(event.key)
      ) {
        event.preventDefault();
        handleInput(event.key);
      }
    }

    window.addEventListener("keydown", handleKeyDown);

    return () => {
      window.removeEventListener("keydown", handleKeyDown);
    };
  }, [handleInput]);

  // Restart game
  function restartGame() {
    setCurrentGuess("");
    setPastGuesses([]);
    setGameStatus("IN_PROGRESS");
    setMessage("");
  }

  // Keyboard color statuses
  const keyStatuses = getKeyStatuses(
    pastGuesses,
    solutionWord
  );

  return (
    <div className="app">

      <header className="header">
        <h1>WORDLE</h1>
        <p>Guess the hidden 5-letter word</p>
      </header>

      <main>

        <GameBoard
          pastGuesses={pastGuesses}
          currentGuess={currentGuess}
          solutionWord={solutionWord}
        />

        {message && (
          <p className="message">{message}</p>
        )}

        <Keyboard
          keyStatuses={keyStatuses}
          onKeyPress={handleInput}
        />

      </main>

      {gameStatus !== "IN_PROGRESS" && (
        <GameModal
          gameStatus={gameStatus}
          solutionWord={solutionWord}
          onRestart={restartGame}
        />
      )}

      <footer>
        Wordle Game | Week 5 React Project
      </footer>

    </div>
  );
}

export default App;
