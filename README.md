# Browser Arcade

A browser-based arcade built with React, Vite, and plain CSS. The first game is
Snake; its game rules are kept separate from the React presentation so they can
be tested and extended independently.

## Snake

Start a round and use the arrow keys or WASD to steer. On touch screens, use the
direction buttons below the board. Eat food to grow and earn points; hitting a
wall or your own body ends the round.

The pure rules live in `src/games/snake/snakeLogic.js`, the React interface and
input handling live in `src/games/snake/SnakeGame.jsx`, and the rules are
specified by `src/games/snake/snakeLogic.test.js`.

## Development

- `npm install` installs the project dependencies.
- `npm run dev` starts the local development server.
- `npm test` runs the pure game-logic tests.
- `npm run build` creates the production build in `dist/`.
