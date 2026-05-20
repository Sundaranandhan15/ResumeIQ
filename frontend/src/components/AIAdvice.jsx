import React from 'react';
import { Sparkles, ArrowUpRight } from 'lucide-react';

export default function AIAdvice({ suggestions }) {
  if (!suggestions || suggestions.length === 0) return null;

  return (
    <div className="space-y-4 w-full">
      <div className="flex items-center gap-2 mb-2">
        <Sparkles className="w-5 h-5 text-[#00f5ff] animate-pulse" />
        <h3 className="neon-text-cyan font-bold text-lg">AI Improvement Advisor</h3>
      </div>

      <div className="grid grid-cols-1 gap-4">
        {suggestions.map((suggestion, index) => (
          <div
            key={index}
            style={{ 
              animationDelay: `${index * 150}ms`,
              animationFillMode: 'forwards'
            }}
            className="glass-card opacity-0 animate-fadeInUp p-4 md:p-5 flex items-start gap-4 transition-all duration-300 relative group overflow-hidden"
          >
            {/* Ambient decorative glowing back element */}
            <div className="absolute right-0 top-0 -z-10 opacity-0 group-hover:opacity-100 transition-opacity duration-500 w-24 h-24 bg-gradient-to-br from-[#8b5cf6]/10 to-[#00f5ff]/0 rounded-full blur-xl" />
            
            {/* Staggered Numbered Badge */}
            <div className="flex-shrink-0 w-8 h-8 rounded-lg bg-gradient-to-br from-[#8b5cf6] to-[#6366f1] text-black font-extrabold flex items-center justify-center text-sm shadow-md shadow-violet-950/40">
              {index + 1}
            </div>

            {/* Content text */}
            <div className="flex-1 space-y-1">
              <p className="text-sm md:text-base text-primary/95 font-medium leading-relaxed">
                {suggestion}
              </p>
            </div>

            {/* Glowing Accent Icon for hover action feedback */}
            <div className="flex-shrink-0 text-muted opacity-0 group-hover:opacity-100 group-hover:text-[#00f5ff] transition-all duration-300">
              <ArrowUpRight className="w-4 h-4 transform group-hover:translate-x-0.5 group-hover:-translate-y-0.5 transition-transform" />
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
