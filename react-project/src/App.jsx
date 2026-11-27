import { useState } from "react";
import Onclick from "./onclick";

function App() {
  const [name, setName] = useState("");

  function changeName(event){
    setName(event.target.value);
  }

  return (
    <>
      <p>Enter name:</p>
      <input 
        type="text" 
        value={name} 
        onChange={changeName} 
      />
      
      <Onclick name={name} />
    </>
  );
}

export default App;