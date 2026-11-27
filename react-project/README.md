# Wordle React Project

A browser-based Wordle-style word puzzle built with React and Vite. The game uses a fixed five-letter target (`SMILE`) for this coursework build.

## Run locally

1. Install Node.js compatible with the included Vite dependencies.
2. From this directory, run `npm install`.
3. Run `npm run dev` and open the local address printed by Vite.
4. Use A-Z and Enter/Backspace, or the on-screen keyboard. A submitted row locks and displays green, yellow, and gray feedback. The game ends after a win or six submitted guesses; choose **Play Again** to restart.

## Project structure

- `src/main.jsx` mounts the game.
- `src/components/week5/App.jsx` owns the solution, current guess, submitted guesses, and status. It installs and cleans up the physical keyboard listener.
- `GameBoard.jsx`, `Row.jsx`, and `Tile.jsx` render the six-by-five board.
- `Keyboard.jsx` renders the clickable keyboard.
- `gameLogic.js` scores duplicate letters and derives the strongest known status for each keyboard key.
- `Wordle.css` contains the board, tile-state, keyboard, modal, and responsive styles.

## Available scripts

- `npm run dev` — start the Vite development server.
- `npm run build` — build the production bundle.
- `npm run preview` — preview the production bundle.
- `npm run lint` — run ESLint.
