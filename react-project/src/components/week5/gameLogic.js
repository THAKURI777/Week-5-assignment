
export function evaluateGuess(guess, solutionWord) {

  const result = Array(5).fill("absent");
  const remaining = solutionWord.split("");

  // Check correct positions
  for (let i = 0; i < 5; i++) {

    if (guess[i] === solutionWord[i]) {
      result[i] = "correct";
      remaining[i] = null;
    }
  }

  // Check present letters
  for (let i = 0; i < 5; i++) {

    if (result[i] === "correct") {
      continue;
    }

    const foundIndex = remaining.indexOf(guess[i]);

    if (foundIndex !== -1) {
      result[i] = "present";
      remaining[foundIndex] = null;
    }
  }

  return result;
}

// Get virtual keyboard colors
export function getKeyStatuses(pastGuesses, solutionWord) {

  const statuses = {};

  const priority = {
    absent: 1,
    present: 2,
    correct: 3
  };

  pastGuesses.forEach((guess) => {

    const results = evaluateGuess(guess, solutionWord);

    guess.split("").forEach((letter, index) => {

      const newStatus = results[index];

      if (
        !statuses[letter] ||
        priority[newStatus] > priority[statuses[letter]]
      ) {
        statuses[letter] = newStatus;
      }
    });
  });

  return statuses;
}
