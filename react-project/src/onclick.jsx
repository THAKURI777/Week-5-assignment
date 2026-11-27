import { useState } from "react";

function Onclick({ name }) {
  const [submittedName, setSubmittedName] = useState("");

  const handleSubmit = () => {
    setSubmittedName(name);
  };

  return (
    <div>
      <button onClick={handleSubmit}>Submit</button>

      {/* Only renders after submittedName has a value */}
      {submittedName && <p>Good morning {submittedName}</p>}
    </div>
  );
}

export default Onclick;