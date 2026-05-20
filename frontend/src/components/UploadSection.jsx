import React, { useState, useRef } from 'react';
import { Upload, FileText, CheckCircle, AlertTriangle } from 'lucide-react';

export default function UploadSection({ onAnalyze }) {
  const [file, setFile] = useState(null);
  const [jobDescription, setJobDescription] = useState('');
  const [dragActive, setDragActive] = useState(false);
  const [error, setError] = useState('');
  const fileInputRef = useRef(null);

  const handleDrag = (e) => {
    e.preventDefault();
    e.stopPropagation();
    if (e.type === "dragenter" || e.type === "dragover") {
      setDragActive(true);
    } else if (e.type === "dragleave") {
      setDragActive(false);
    }
  };

  const validateAndSetFile = (selectedFile) => {
    setError('');
    if (!selectedFile) return;
    setFile(selectedFile);
  };

  const handleDrop = (e) => {
    e.preventDefault();
    e.stopPropagation();
    setDragActive(false);
    
    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      validateAndSetFile(e.dataTransfer.files[0]);
    }
  };

  const handleFileChange = (e) => {
    if (e.target.files && e.target.files[0]) {
      validateAndSetFile(e.target.files[0]);
    }
  };

  const onButtonClick = () => {
    fileInputRef.current.click();
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    setError('');
    
    if (!file) {
      setError('Please upload a resume (PDF) before continuing.');
      return;
    }
    
    // Check PDF extension or MIME type
    const isPDF = file.type === 'application/pdf' || file.name.toLowerCase().endsWith('.pdf');
    if (!isPDF) {
      setError('Please upload a PDF format resume only.');
      return;
    }
    
    if (!jobDescription.trim() || jobDescription.trim().length < 20) {
      setError('Please paste a detailed job description (minimum 20 characters) to get accurate results.');
      return;
    }
    
    onAnalyze(file, jobDescription);
  };

  return (
    <div className="glass-card animate-fadeInUp w-full max-w-4xl mx-auto">
      <div className="text-center mb-8 md:mb-12">
        <h1 className="neon-text-cyan text-4xl md:text-5xl font-extrabold mb-4">
          ResumeIQ
        </h1>
        <p className="text-secondary max-w-xl mx-auto text-sm md:text-base">
          Futuristic AI-Powered Resume Analyzer & Job Matcher. Match your skills, identify gaps, and get instant recommendations.
        </p>
      </div>

      <form onSubmit={handleSubmit} className="space-y-6">
        {error && (
          <div className="glass-card border-l-4 border-l-rose p-4 flex items-start gap-3 bg-red-950/20 text-rose text-sm rounded-lg">
            <AlertTriangle className="w-5 h-5 flex-shrink-0 mt-0.5" />
            <p>{error}</p>
          </div>
        )}

        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          {/* Resume Upload Area */}
          <div className="flex flex-col space-y-2">
            <label className="neon-text-violet text-sm font-semibold tracking-wider uppercase">
              1. Upload Resume (PDF)
            </label>
            
            <div
              onDragEnter={handleDrag}
              onDragOver={handleDrag}
              onDragLeave={handleDrag}
              onDrop={handleDrop}
              onClick={onButtonClick}
              className={`glass-card flex-1 min-h-[250px] border-2 border-dashed flex flex-col items-center justify-center p-6 text-center cursor-pointer select-none rounded-2xl transition-all duration-300 ${
                dragActive 
                  ? 'border-[#00f5ff] bg-cyan-950/15 shadow-[0_0_20px_rgba(0,245,255,0.15)] scale-[1.01]' 
                  : file 
                  ? 'border-[#10b981] bg-emerald-950/5' 
                  : 'border-white/10 hover:border-[#8b5cf6]/50 hover:bg-violet-950/5'
              }`}
            >
              <input
                ref={fileInputRef}
                type="file"
                className="hidden"
                accept=".pdf"
                onChange={handleFileChange}
              />
              
              {file ? (
                <div className="space-y-4 flex flex-col items-center">
                  <div className="w-16 h-16 rounded-full bg-emerald-950/40 border border-emerald-500/30 flex items-center justify-center text-emerald-400">
                    <CheckCircle className="w-8 h-8" />
                  </div>
                  <div className="space-y-1">
                    <p className="font-semibold text-primary max-w-[250px] truncate">
                      {file.name}
                    </p>
                    <p className="text-xs text-muted">
                      {(file.size / (1024 * 1024)).toFixed(2)} MB • Click to replace
                    </p>
                  </div>
                </div>
              ) : (
                <div className="space-y-4 flex flex-col items-center">
                  <div className="w-16 h-16 rounded-full bg-violet-950/40 border border-[#8b5cf6]/30 flex items-center justify-center text-[#8b5cf6] group-hover:scale-110 transition-transform">
                    <Upload className="w-7 h-7" />
                  </div>
                  <div className="space-y-2">
                    <p className="font-semibold text-primary">
                      Drag & drop your resume
                    </p>
                    <p className="text-xs text-secondary max-w-[200px] mx-auto">
                      or click to browse your local files. Requires PDF format.
                    </p>
                  </div>
                </div>
              )}
            </div>
          </div>

          {/* Job Description Textarea */}
          <div className="flex flex-col space-y-2">
            <label className="neon-text-violet text-sm font-semibold tracking-wider uppercase">
              2. Target Job Description
            </label>
            
            <textarea
              value={jobDescription}
              onChange={(e) => setJobDescription(e.target.value)}
              placeholder="Paste the target job description here... (Include required technical skills like Python, React, AWS, Docker, PostgreSQL, etc.)"
              style={{
                width: '100%',
                minHeight: '160px',
                background: 'rgba(255,255,255,0.05)',
                border: '1px solid rgba(0,245,255,0.3)',
                borderRadius: '12px',
                padding: '16px',
                color: '#e2e8f0',
                fontFamily: 'DM Sans, sans-serif',
                fontSize: '14px',
                resize: 'vertical',
                outline: 'none',
                marginTop: '8px',
                display: 'block'
              }}
            />
          </div>
        </div>

        {/* Submit Button */}
        <div className="text-center pt-4">
          <button
            type="submit"
            className="btn-primary w-full md:w-auto"
          >
            Analyze Now
          </button>
        </div>
      </form>
    </div>
  );
}
