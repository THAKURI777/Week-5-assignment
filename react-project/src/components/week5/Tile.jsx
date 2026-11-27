
function Tile({ letter, status }) {

  return (
    <div
      className={`tile ${status} ${letter ? "filled" : ""}`}
    >
      {letter}
    </div>
  );
}

export default Tile;
