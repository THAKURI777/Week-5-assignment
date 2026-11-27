
function Keyboard({ keyStatuses, onKeyPress }) {

  const rows = [
    ["Q", "W", "E", "R", "T", "Y", "U", "I", "O", "P"],
    ["A", "S", "D", "F", "G", "H", "J", "K", "L"],
    ["Enter", "Z", "X", "C", "V", "B", "N", "M", "Backspace"]
  ];

  return (
    <div className="keyboard">

      {rows.map((row, index) => (
        <div className="keyboard-row" key={index}>

          {row.map((key) => {

            const status = keyStatuses[key] || "";

            const isWide = key === "Enter" || key === "Backspace";

            return (
              <button
                key={key}
                className={`key ${status} ${isWide ? "wide-key" : ""}`}
                onClick={() => onKeyPress(key)}
                type="button"
              >
                {key === "Backspace" ? "⌫" : key}
              </button>
            );
          })}

        </div>
      ))}

    </div>
  );
}

export default Keyboard;

