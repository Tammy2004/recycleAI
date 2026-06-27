import React from 'react'

const Progress = () => {
  return (
    <>
      <div className="radial-progress" style={{"--value":0} as React.CSSProperties} 
        aria-valuenow={0} role="progressbar">0%</div>

      <div className="radial-progress" style={{"--value":20} as React.CSSProperties} 
      aria-valuenow={20} role="progressbar">20%</div>

      <div className="radial-progress" style={{"--value":60} as React.CSSProperties} 
        aria-valuenow={60} role="progressbar">60%</div>

      <div className="radial-progress" style={{"--value":80} as React.CSSProperties} 
        aria-valuenow={80} role="progressbar">80%</div>

      <div className="radial-progress" style={{"--value":100} as React.CSSProperties} 
        aria-valuenow={100} role="progressbar">100%</div>
    </>
  )
}

export default Progress
