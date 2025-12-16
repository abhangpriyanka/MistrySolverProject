import React, { useState } from "react";
import Sidebar from "./components/Sidebar";
import MainArea from "./components/MainArea";
import "./App.css";

function App() {
  const [sidebarItems, setSidebarItems] = useState([]);

  const handlePickHammer = (hammerImg) => {
    setSidebarItems([...sidebarItems, hammerImg]);
  };

  return (
    <div className="container">
      <Sidebar items={sidebarItems} />
      <MainArea onPickHammer={handlePickHammer} />
    </div>
  );
}

export default App;
