import React from "react";

const About: React.FC = () => {
  return (
    <div className="flex flex-col items-center justify-center min-h-screen bg-[#e4e4e4] p-8">
      <h1 className="text-4xl font-bold mb-4" style={{ color: '#2ec886' }}>Welcome to Re:cycle</h1>
      <p className="text-lg max-w-2xl text-center mb-8 text-gray-700">
        Re:cycle is an AI-powered waste classification platform designed to help you sort recyclables efficiently and accurately. Our system uses advanced computer vision models to classify waste in real time, making recycling easier for everyone.
      </p>
      <div className="flex flex-col md:flex-row gap-8 w-full max-w-4xl">
        <div className="flex-1 bg-white rounded shadow p-6">
          <h2 className="text-2xl font-semibold mb-2" style={{ color: '#2ec886' }}>How It Works</h2>
          <ul className="list-disc pl-6 text-gray-700">
            <li>Use your webcam or upload an image to classify waste items.</li>
            <li>Our AI model predicts the material type (glass, metal, paper, plastic, or other).</li>
            <li>Get instant feedback and confidence scores for each prediction.</li>
          </ul>
        </div>
        <div className="flex-1 bg-white rounded shadow p-6">
          <h2 className="text-2xl font-semibold mb-2" style={{ color: '#2ec886' }}>Why Re:cycle?</h2>
          <ul className="list-disc pl-6 text-gray-700">
            <li>Promotes sustainable recycling habits.</li>
            <li>Reduces contamination in recycling streams.</li>
            <li>Empowers communities to recycle smarter.</li>
          </ul>
        </div>
      </div>
      <div className="mt-10 text-gray-500 text-sm">&copy; {new Date().getFullYear()} Re:cycle. All rights reserved.</div>
    </div>
  );
};

export default About;
