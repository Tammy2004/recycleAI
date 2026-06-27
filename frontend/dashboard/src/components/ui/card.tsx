import React from 'react'

type CardProps = {
  label?: string
  confidence?: string
  latency?: string
}

const Card = ({ label = 'XX', confidence = 'XX', latency = '92ms' }: CardProps) => {
  return (
    <div className="p-4 rounded shadow bg-white w-80">
      <div className="text-base text-black text-left space-y-1">
        <div><strong>Label:</strong> {label}</div>
        <div><strong>Confidence:</strong> {confidence}</div>
        <div><strong>Latency:</strong> {latency}</div>
      </div>
    </div>
  )
}

export default Card;
