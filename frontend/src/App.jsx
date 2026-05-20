import React, { useState, useEffect } from 'react';
import axios from 'axios';
import UploadSection from './components/UploadSection';
import ResultsDashboard from './components/ResultsDashboard';
import { Loader2, CheckCircle2, Circle, AlertCircle, Sparkles } from 'lucide-react';

const API_BASE_URL = 'http://localhost:8000';

const LOADING_STEPS = [
  "Parsing PDF...",
  "Extracting Skills...",
  "Matching with Job Description...",
  "Generating AI Advice..."
];

export default function App() {
  const [appState, setAppState] = useState('idle'); // idle | loading | results
  const [loadingStep, setLoadingStep] = useState(0);
  const [results, setResults] = useState(null);
  const [errorMsg, setErrorMsg] = useState('');
  const [showToast, setShowToast] = useState(false);

  // Auto-dismiss error toast
  useEffect(() => {
    if (errorMsg) {
      setShowToast(true);
      const timer = setTimeout(() => {
        setShowToast(false);
        setErrorMsg('');
      }, 5000);
      return () => clearTimeout(timer);
    }
  }, [errorMsg]);

  // Loading steps staged simulation in parallel with API call
  useEffect(() => {
    let interval;
    if (appState === 'loading') {
      setLoadingStep(0);
      interval = setInterval(() => {
        setLoadingStep((prev) => {
          if (prev < LOADING_STEPS.length - 1) {
            return prev + 1;
          }
          return prev;
        });
      }, 1000); // Progress to next step every 1.0s
    }
    return () => clearInterval(interval);
  }, [appState]);

  const handleAnalyze = async (file, jobDescription) => {
    setErrorMsg('');
    setAppState('loading');
    setResults(null);

    const formData = new FormData();
    formData.append('resume', file);
    formData.append('job_description', jobDescription);

    const startTime = Date.now();

    try {
      // Direct call to FastAPI endpoint
      const response = await axios.post(`${API_BASE_URL}/analyze`, formData, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
        timeout: 25000, // 25s timeout limit
      });

      const apiDuration = Date.now() - startTime;
      const minDuration = 4000; // Force 4s minimum loading animation for smooth experience
      const remainingTime = Math.max(0, minDuration - apiDuration);

      // Delay showing results until loading animation finishes all steps
      setTimeout(() => {
        setResults(response.data);
        setAppState('results');
      }, remainingTime);

    } catch (error) {
      console.error('API Error during analysis:', error);
      let errMsg = 'Failed to connect to the analysis server. Make sure the backend docker container is running.';
      
      if (error.response && error.response.data && error.response.data.detail) {
        errMsg = error.response.data.detail;
      } else if (error.message) {
        errMsg = error.message;
      }
      
      setErrorMsg(errMsg);
      setAppState('idle');
    }
  };

  const handleReset = () => {
    setAppState('idle');
    setResults(null);
    setLoadingStep(0);
  };

  return (
    <div className="min-h-screen flex flex-col justify-between relative" style={{ maxWidth: '1200px', margin: 'auto', padding: '40px 20px' }}>
      
      {/* Dynamic Background Stars Visuals */}
      <div className="absolute inset-0 bg-[radial-gradient(ellipse_at_top,_var(--tw-gradient-stops))] from-slate-900/10 via-[#06060f] to-[#06060f] -z-20" />
      
      {/* Toast Alert Notification */}
      {showToast && (
        <div className="fixed top-6 left-1/2 transform -translate-x-1/2 z-50 animate-fadeInUp w-full max-w-md px-4 pointer-events-auto">
          <div className="glass-card border-l-4 border-l-rose p-4 flex items-center justify-between bg-[#1f0d14]/90 text-rose rounded-xl shadow-[0_0_30px_rgba(244,63,94,0.25)]">
            <div className="flex items-center gap-3">
              <AlertCircle className="w-5 h-5 flex-shrink-0" />
              <div className="space-y-0.5">
                <p className="font-extrabold text-xs uppercase tracking-wider text-rose">Error Encountered</p>
                <p className="text-xs text-primary/95">{errorMsg}</p>
              </div>
            </div>
            <button 
              onClick={() => setShowToast(false)} 
              className="text-muted hover:text-rose transition-colors text-xs font-bold px-2 py-1 bg-white/5 rounded"
            >
              Dismiss
            </button>
          </div>
        </div>
      )}

      {/* Main Content Area */}
      <main className="flex-grow flex items-center justify-center py-4 w-full">
        {appState === 'idle' && (
          <UploadSection onAnalyze={handleAnalyze} />
        )}

        {appState === 'loading' && (
          <div className="glass-card animate-fadeInUp max-w-md w-full p-8 text-center rounded-2xl relative overflow-hidden">
            <div className="absolute -right-12 -top-12 w-32 h-32 bg-cyan-500/10 rounded-full blur-2xl animate-pulse" />
            <div className="absolute -left-12 -bottom-12 w-32 h-32 bg-violet-500/10 rounded-full blur-2xl animate-pulse" />
            
            <div className="relative z-10 space-y-8">
              <div className="flex flex-col items-center justify-center">
                <div className="relative">
                  <div className="w-20 h-20 rounded-full border border-white/5 flex items-center justify-center bg-cyan-950/20">
                    <Sparkles className="w-8 h-8 text-[#00f5ff] animate-pulse" />
                  </div>
                  <div className="absolute inset-0 rounded-full border-2 border-t-[#00f5ff] border-r-[#8b5cf6] border-b-transparent border-l-transparent animate-spin" />
                </div>
                <h3 className="neon-text-cyan text-xl font-bold tracking-tight mt-6">Analyzing Profile</h3>
                <p className="text-xs text-secondary mt-1 max-w-[250px] mx-auto">
                  Our neural networks are mapping your resume alignment...
                </p>
              </div>

              {/* 4 Loading Steps Sequential Display */}
              <div className="space-y-3.5 text-left border-t border-white/5 pt-6 max-w-[280px] mx-auto">
                {LOADING_STEPS.map((step, index) => {
                  const isCompleted = loadingStep > index;
                  const isActive = loadingStep === index;
                  
                  return (
                    <div 
                      key={index} 
                      className={`flex items-center gap-3 transition-colors duration-500 ${
                        isActive 
                          ? 'text-[#00f5ff]' 
                          : isCompleted 
                          ? 'text-secondary/70' 
                          : 'text-muted'
                      }`}
                    >
                      {isCompleted ? (
                        <CheckCircle2 className="w-5 h-5 text-[#10b981] flex-shrink-0 animate-scale-in" />
                      ) : isActive ? (
                        <Loader2 className="w-5 h-5 text-[#00f5ff] animate-spin flex-shrink-0" />
                      ) : (
                        <Circle className="w-5 h-5 text-muted flex-shrink-0" />
                      )}
                      
                      <span className={`text-xs md:text-sm font-semibold tracking-wide ${
                        isActive ? 'font-extrabold text-[#00f5ff]' : ''
                      }`}>
                        {step}
                      </span>
                    </div>
                  );
                })}
              </div>
            </div>
          </div>
        )}

        {appState === 'results' && results && (
          <ResultsDashboard results={results} onReset={handleReset} />
        )}
      </main>

      {/* Footer Branding Section */}
      <footer className="text-center text-[10px] text-muted tracking-widest uppercase py-4 border-t border-white/5 max-w-xl mx-auto w-full">
        <span>ResumeIQ • Developed by Sundaranandhan R J • SRM IST</span>
      </footer>
    </div>
  );
}
