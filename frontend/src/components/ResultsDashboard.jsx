import React from 'react';
import ScoreMeter from './ScoreMeter';
import SkillChart from './SkillChart';
import AIAdvice from './AIAdvice';
import { RotateCcw, CheckCircle2, XCircle, FileCheck2, Lightbulb } from 'lucide-react';

export default function ResultsDashboard({ results, onReset }) {
  const { match_score, matched_skills, missing_skills, ai_suggestions, summary } = results;

  return (
    <div className="glass-card animate-fadeInUp w-full max-w-6xl mx-auto space-y-6">
      
      {/* Dashboard Top Header */}
      <div className="flex flex-col md:flex-row justify-between items-start md:items-center gap-4 border-b border-white/5 pb-5">
        <div>
          <h2 className="neon-text-cyan text-2xl md:text-3xl font-extrabold flex items-center gap-2">
            <FileCheck2 className="w-8 h-8 text-[#00f5ff]" />
            Analysis Dashboard
          </h2>
          <p className="text-xs md:text-sm text-secondary">
            AI-powered comparison report generated successfully.
          </p>
        </div>
        
        <button
          onClick={onReset}
          className="btn-primary"
        >
          Analyze Another
        </button>
      </div>

      {/* AI Alignment Summary Banner */}
      <div className="glass-card p-5 bg-gradient-to-r from-violet-950/20 to-cyan-950/20 border border-[#8b5cf6]/25 flex items-start gap-4">
        <div className="p-2 bg-[#8b5cf6]/10 rounded-lg text-[#8b5cf6]">
          <Lightbulb className="w-5 h-5 animate-pulse" />
        </div>
        <div className="space-y-1">
          <h4 className="neon-text-violet text-xs uppercase font-extrabold tracking-wider">
            Advisor Alignment Summary
          </h4>
          <p className="text-sm md:text-base text-primary/90 leading-relaxed font-medium">
            {summary}
          </p>
        </div>
      </div>

      {/* Main Grid: Left statistics, Right visual charts & suggestions */}
      <div className="dashboard-grid">
        
        {/* Left Column (Match score & categorized tag groups) */}
        <div className="flex flex-col gap-6">
          {/* Score Meter Panel */}
          <div className="h-[280px]">
            <ScoreMeter score={match_score} />
          </div>

          {/* Matched Skills List */}
          <div className="glass-card p-5 flex-1 flex flex-col justify-between">
            <div>
              <div className="flex justify-between items-center mb-3">
                <h4 className="neon-text-violet text-sm font-bold flex items-center gap-2">
                  <CheckCircle2 className="w-4 h-4 text-[#10b981]" />
                  Matched Skills
                </h4>
                <span className="text-[10px] px-2 py-0.5 rounded-full bg-[#10b981]/15 text-[#10b981] font-bold">
                  {matched_skills.length} Found
                </span>
              </div>

              {matched_skills.length > 0 ? (
                <div style={{ display:'flex', flexWrap:'wrap', gap:'8px', marginTop:'8px' }}>
                  {matched_skills.map((skill, i) => (
                    <span key={i} style={{
                      background: 'rgba(16,185,129,0.15)',
                      border: '1px solid rgba(16,185,129,0.4)',
                      color: '#10b981',
                      borderRadius: '20px',
                      padding: '4px 12px',
                      fontSize: '12px',
                      fontFamily: 'DM Sans, sans-serif'
                    }}>{skill}</span>
                  ))}
                </div>
              ) : (
                <p className="text-xs text-muted py-2">No technical matching skills identified.</p>
              )}
            </div>
          </div>

          {/* Missing Skills List */}
          <div className="glass-card p-5 flex-1 flex flex-col justify-between">
            <div>
              <div className="flex justify-between items-center mb-3">
                <h4 className="neon-text-violet text-sm font-bold flex items-center gap-2">
                  <XCircle className="w-4 h-4 text-[#f43f5e]" />
                  Missing Skills
                </h4>
                <span className="text-[10px] px-2 py-0.5 rounded-full bg-[#f43f5e]/15 text-[#f43f5e] font-bold">
                  {missing_skills.length} Gap{missing_skills.length !== 1 ? 's' : ''}
                </span>
              </div>

              {missing_skills.length > 0 ? (
                <div style={{ display:'flex', flexWrap:'wrap', gap:'8px', marginTop:'8px' }}>
                  {missing_skills.map((skill, i) => (
                    <span key={i} style={{
                      background: 'rgba(244,63,94,0.15)',
                      border: '1px solid rgba(244,63,94,0.4)',
                      color: '#f43f5e',
                      borderRadius: '20px',
                      padding: '4px 12px',
                      fontSize: '12px',
                      fontFamily: 'DM Sans, sans-serif'
                    }}>{skill}</span>
                  ))}
                </div>
              ) : (
                <p className="text-xs text-muted py-2">Exceptional! No missing tech skills identified.</p>
              )}
            </div>
          </div>

        </div>

        {/* Right Column (Bar charts & concrete action cards) */}
        <div className="space-y-6">
          <SkillChart matchedSkills={matched_skills} missingSkills={missing_skills} />
          
          <AIAdvice suggestions={ai_suggestions} />
        </div>

      </div>

      {/* Big Bottom Reset Action button for mobile/easy exit */}
      <div className="text-center pt-8 border-t border-white/5">
        <button
          onClick={onReset}
          className="btn-primary"
        >
          Analyze Another Resume
        </button>
      </div>

    </div>
  );
}
