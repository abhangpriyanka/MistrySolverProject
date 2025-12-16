import React from "react";

function Sidebar({ items }) {
  return (
    <div className="sidebar">
      <h2>Inventory</h2>
      <ul>
        {items.map((item, index) => (
          <li key={index}>
            <img src={item} alt="tool" className="sidebar-item" />
          </li>
        ))}
      </ul>
    </div>
  );
}

export default Sidebar;
