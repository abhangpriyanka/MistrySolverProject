import React, { useState } from "react";
import Sidebar from "./Sidebar";
import MainArea from "./MainArea";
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
} m 
export default App;
