import React, { useRef, useState, useEffect } from "react";
import Card from './components/ui/Card';

const Home: React.FC = () => {
  const [inference, setInference] = useState({ label: 'XX', confidence: 'XX', latency: '92ms' });
  const [uploadedImage, setUploadedImage] = useState<string | null>(null);
  const fileInputRef = useRef<HTMLInputElement | null>(null);

  // Poll inference results every second
  useEffect(() => {
    const interval = setInterval(() => {
      fetch("http://localhost:5000/inference_results")
        .then(res => res.json())
        .then(data => {
          setInference({
            label: data.label || 'XX',
            confidence: data.confidence ? data.confidence.toFixed ? data.confidence.toFixed(2) : data.confidence : 'XX',
            latency: data.latency || '92ms'
          });
        })
        .catch(() => {
          setInference({ label: 'XX', confidence: 'XX', latency: '92ms' });
        });
    }, 1000);
    return () => clearInterval(interval);
  }, []);

  // Handle file upload
  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files[0]) {
      const reader = new FileReader();
      reader.onload = (event) => {
        setUploadedImage(event.target?.result as string);
      };
      reader.readAsDataURL(e.target.files[0]);
    }
  };

  const handleUpload = (e: React.FormEvent) => {
    e.preventDefault();
    // Here you would send the file to your backend API
    // For now, just display the image locally
  };

  return (
    <div className="flex w-full gap-8 p-8">
      {/* Left column: Camera preview */}
      <div className="flex-1 flex flex-col items-center justify-center">
        <span className="mb-2 text-lg font-semibold" style={{ color: 'black' }}>Camera Preview</span>
        <img
          src="http://localhost:5000/video_feed"
          width={640}
          height={480}
          style={{ border: "2px solid #333", maxWidth: "100%" }}
          alt="Webcam feed"
        />
      </div>
      {/* Right column: Card */}
      <div className="flex-1 flex items-center justify-center">
        <div className="w-full max-w-md bg-white shadow rounded p-6">
          <span className="mb-2 text-lg font-semibold block text-center" style={{ color: 'black' }}>Results</span>
          
          {/* Use Card as JSX element and pass props */}
          <Card label={inference.label} confidence={inference.confidence} latency={inference.latency} />
        </div>
      </div>
      <div className="flex-1 flex items-center justify-center mt-4">
        <button
          className="bg-[#2ec886] hover:bg-[#25a06d] text-white font-semibold py-2 px-6 rounded shadow"
          onClick={async () => {
            // Fetch current inference result
            const res = await fetch("http://localhost:5000/inference_results");
            const data = await res.json();
            // Save result to backend
            await fetch("http://localhost:5000/save_result", {
              method: "POST",
              headers: { "Content-Type": "application/json" },
              body: JSON.stringify({ ...data, timestamp: new Date().toISOString() })
            });
            alert("Result saved!");
          }}
        >
          Save Result
        </button>
      </div>
    </div>
  );
};

export default Home;
