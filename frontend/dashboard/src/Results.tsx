import React, { useEffect, useState } from "react";

const Results: React.FC = () => {
  const [results, setResults] = useState<any[]>([]);
  useEffect(() => {
    fetch('/get_results')
      .then((res) => res.json())
      .then((data) => setResults(data));
  }, []);
  return (
    <div className="flex flex-col items-center justify-center min-h-screen bg-[#e4e4e4] p-8">
      <h1 className="text-4xl font-bold mb-4" style={{ color: '#2ec886' }}>Results</h1>
      <p className="text-lg max-w-2xl text-center mb-8 text-gray-700">
        Here you can view the results of your recent waste classification sessions. Each entry shows the predicted label, confidence score, and latency for the inference. Use this page to review your recycling activity and track your progress over time.
      </p>
      <div className="w-full max-w-2xl bg-white rounded shadow p-6">
        <h2 className="text-xl font-semibold mb-4" style={{ color: '#2ec886' }}>Recent Classifications</h2>
        <div className="overflow-x-auto">
          <table className="table w-full">
            <thead>
              <tr>
                <th>#</th>
                <th>Label</th>
                <th>Confidence</th>
                <th>Latency</th>
                <th>Timestamp</th>
              </tr>
            </thead>
            <tbody>
              {results.length === 0 ? (
                <tr><td colSpan={5} className="text-center">No results saved yet.</td></tr>
              ) : (
                results.map((r, i) => (
                  <tr key={i}>
                    <td>{i + 1}</td>
                    <td>{r.label}</td>
                    <td>{r.confidence}</td>
                    <td>{r.latency}</td>
                    <td>{r.timestamp || '-'}</td>
                  </tr>
                ))
              )}
            </tbody>
          </table>
        </div>
      </div>
      <div className="mt-10 text-gray-500 text-sm">&copy; {new Date().getFullYear()} Re:cycle. All rights reserved.</div>
    </div>
  );
};

export default Results;
