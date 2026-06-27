import { useEffect, useState } from 'react';
import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import Home from "./Home";
import About from "./About";
import Results from "./Results";
import Card from './components/ui/Card'
import Stats from './components/ui/Stats'
import Progress from './components/ui/Progress'
import './App.css'
import Dashboard from "./Dashboard";

function App() {
  // const [count, setCount] = useState(0)
  const [message, setMessage] = useState('');

  // connects to flask backend
   useEffect(() => {
    fetch('http://127.0.0.1:5000/api/hello')  // call Flask API
      .then(res => res.json())
      .then(data => setMessage(data.message));
  }, []);

  return (
    <Router>
      {/* Universal Header */}
      <div className="navbar shadow-sm w-full" style={{ backgroundColor: '#e4e4e4' }}>
        <div className="flex-1">
          <a className="btn btn-ghost text-xl" style={{ color: '#2ec886' }}>Re:cycle</a>
        </div>
        <div className="flex-none">
          <ul className="menu menu-horizontal px-1">
            <li><a href="/about" style={{ color: '#2ec886' }}>Home</a></li>
            <li><a href="/home" style={{ color: '#2ec886' }}>Classify</a></li>
            <li><a href="/results" style={{ color: '#2ec886' }}>Results</a></li>
            <li><a href="/dashboard" style={{ color: '#2ec886' }}>Dashboard</a></li>
          </ul>
        </div>
      </div>
      {/* Page Content */}
      <Routes>
        <Route path="/about" element={<About />} />
        <Route path="/home" element={<Home />} />
        <Route path="/results" element={<Results />} />
        <Route path="/dashboard" element={<Dashboard />} />
      </Routes>
    </Router>
  );
}

export default App
