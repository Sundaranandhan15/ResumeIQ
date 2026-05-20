import React, { useState, useEffect } from 'react';

export default function ScoreMeter({ score }) {
  const [animatedScore, setAnimatedScore] = useState(0);

  useEffect(() => {
    let start = 0;
    const end = Math.min(100, Math.max(0, score)); // clamp score
    if (end === 0) return;

    const duration = 1500; // 1.5s
    const startTime = performance.now();

    const animate = (currentTime) => {
      const elapsed = currentTime - startTime;
      const progress = Math.min(elapsed / duration, 1);
      
      // Ease out cubic
      const easeProgress = 1 - Math.pow(1 - progress, 3);
      
      const currentVal = Math.round(easeProgress * end);
      setAnimatedScore(currentVal);

      if (progress < 1) {
        requestAnimationFrame(animate);
      }
    };

    requestAnimationFrame(animate);
  }, [score]);

  // SVG parameters
  const radius = 80;
  const circumference = 2 * Math.PI * radius;
  const offset = circumference - (animatedScore / 100) * circumference;

  // Determine color matching requirements
  let glowColor = 'rgba(244, 63, 94, 0.25)';

  if (animatedScore >= 70) {
    glowColor = 'rgba(16, 185, 129, 0.25)';
  } else if (animatedScore >= 40) {
    glowColor = 'rgba(245, 158, 11, 0.25)';
  }

  return (
    <div className="glass-card flex flex-col items-center justify-center p-6 text-center h-full relative overflow-hidden">
      {/* Background neon visual ambient element */}
      <div 
        className="absolute inset-0 -z-10 opacity-30 transition-all duration-1000"
        style={{
          background: `radial-gradient(circle at center, ${glowColor} 0%, rgba(6,6,15,0) 65%)`
        }}
      />
      
      <h3 className="neon-text-violet font-semibold text-xs tracking-widest uppercase mb-4">
        Match Strength
      </h3>

      <div className="relative w-44 h-44 flex items-center justify-center">
        {/* Animated Circle Ring */}
        <svg className="w-full h-full transform -rotate-90" viewBox="0 0 200 200">
          {/* Background circle track */}
          <circle
            cx="100"
            cy="100"
            r={radius}
            stroke="rgba(255,255,255,0.1)"
            strokeWidth="12"
            fill="none"
          />
          {/* Progress circle */}
          <circle
            cx="100"
            cy="100"
            r={radius}
            stroke={score >= 70 ? '#10b981' : score >= 40 ? '#f59e0b' : '#f43f5e'}
            strokeWidth="12"
            strokeLinecap="round"
            fill="none"
            strokeDasharray={circumference}
            strokeDashoffset={offset}
            style={{ transition: 'stroke-dashoffset 1.5s ease-out' }}
          />
          {/* SVG Center Text */}
          <text
            x="100"
            y="100"
            fill="white"
            fontSize="42"
            fontWeight="700"
            textAnchor="middle"
            dominantBaseline="middle"
            fontFamily="Space Grotesk"
            transform="rotate(90 100 100)"
          >
            {animatedScore}%
          </text>
        </svg>
      </div>

      <div className="mt-4 px-4 py-1.5 rounded-full bg-white/5 border border-white/8 text-[11px] font-semibold text-secondary">
        {animatedScore >= 70 ? (
          <span className="text-[#10b981]">🚀 High Fit Candidate</span>
        ) : animatedScore >= 40 ? (
          <span className="text-[#f59e0b]">⚡ Moderate Match</span>
        ) : (
          <span className="text-[#f43f5e]">⚠️ Gaps to Address</span>
        )}
      </div>
    </div>
  );
}
