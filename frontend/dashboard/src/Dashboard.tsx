import React from "react";

const Dashboard: React.FC = () => {
  return (
    <div className="min-h-screen bg-[#e4e4e4] p-8 font-sans">
      <div className="max-w-5xl mx-auto bg-white rounded shadow p-8 border border-gray-200">
        {/* Header */}
        <div className="flex flex-col md:flex-row justify-between items-center mb-8">
          <h1 className="text-3xl font-bold mb-2 md:mb-0" style={{ color: '#2ec886' }}>Re:cycle Dashboard</h1>
        </div>
        {/* KPI Cards */}
        <div className="grid grid-cols-2 md:grid-cols-4 gap-6 mb-8">
          <div className="bg-[#f6fff9] border border-[#2ec886] rounded p-4 text-center">
            <div className="text-sm text-gray-500">Accuracy</div>
            <div className="text-2xl font-bold" style={{ color: '#2ec886' }}>92.4%</div>
          </div>
          <div className="bg-[#f6fff9] border border-[#2ec886] rounded p-4 text-center">
            <div className="text-sm text-gray-500">Misclass Rate</div>
            <div className="text-2xl font-bold text-blue-700">7.6%</div>
          </div>
          <div className="bg-[#f6fff9] border border-[#2ec886] rounded p-4 text-center">
            <div className="text-sm text-gray-500">Avg Conf</div>
            <div className="text-2xl font-bold">0.84</div>
          </div>
          <div className="bg-[#f6fff9] border border-[#2ec886] rounded p-4 text-center">
            <div className="text-sm text-gray-500"># Images Proc</div>
            <div className="text-2xl font-bold text-blue-700">1,204</div>
          </div>
        </div>
        {/* Charts */}
        <div className="grid grid-cols-1 md:grid-cols-2 gap-8 mb-8">
          <div className="bg-[#f6fff9] border border-gray-200 rounded p-4">
            <div className="font-semibold mb-2" style={{ color: '#2ec886' }}>Class Distribution (bar)</div>
            <div className="space-y-1 text-left">
              <div>Plastic <span className="inline-block bg-[#2ec886] h-4 w-24 rounded"></span></div>
              <div>Glass <span className="inline-block bg-[#2ec886] h-4 w-16 rounded"></span></div>
              <div>Paper <span className="inline-block bg-[#2ec886] h-4 w-20 rounded"></span></div>
              <div>Metal <span className="inline-block bg-[#2ec886] h-4 w-12 rounded"></span></div>
              <div>Other <span className="inline-block bg-[#2ec886] h-4 w-8 rounded"></span></div>
            </div>
          </div>
          <div className="bg-[#f6fff9] border border-gray-200 rounded p-4">
            <div className="font-semibold mb-2" style={{ color: '#2ec886' }}>Confidence Histogram</div>
            <div className="space-y-1 text-left text-sm">
              <div>0.0-0.2 <span className="inline-block bg-blue-300 h-3 w-4 rounded"></span></div>
              <div>0.2-0.4 <span className="inline-block bg-blue-400 h-3 w-12 rounded"></span></div>
              <div>0.4-0.6 <span className="inline-block bg-blue-500 h-3 w-20 rounded"></span> <span className="ml-2 text-xs text-gray-500">&larr; threshold</span></div>
              <div>0.6-0.8 <span className="inline-block bg-blue-600 h-3 w-32 rounded"></span></div>
              <div>0.8-1.0 <span className="inline-block bg-blue-700 h-3 w-40 rounded"></span></div>
            </div>
          </div>
        </div>
        {/* Hard Cases & Disagreements */}
        <div className="bg-[#f6fff9] border border-gray-200 rounded p-4 mb-8">
          <div className="font-semibold mb-2" style={{ color: '#2ec886' }}>Hard Cases & Disagreements</div>
          <div className="text-sm text-gray-700">
            img_1020: CNN=Glass(<span className="text-blue-700">0.58</span>, &#9651; low), QCNN=Plastic(<span className="text-blue-700">0.74</span>), Disagree=Yes<br />
            img_0988: CNN=Paper(<span className="text-blue-700">0.61</span>, &#9651; low), QCNN=Other(<span className="text-blue-700">0.65</span>), Disagree=Yes
          </div>
        </div>
        {/* Environmental & Ops Estimates */}
        <div className="bg-[#f6fff9] border border-gray-200 rounded p-4">
          <div className="font-semibold mb-2" style={{ color: '#2ec886' }}>Environmental & Ops Estimates (simple)</div>
          <div className="text-sm text-gray-700">
            CO<sub>2</sub> avoided (est.): <span className="text-blue-700">210 kg</span> | Contamination reduction (est.): <span className="text-blue-700">15%</span><br />
            <span className="text-xs text-gray-500">Notes: based on # images, <span className="text-pink-600">class</span> mix, simple factors configurable</span>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;
