import React, { useMemo } from 'react';
import { BarChart, Bar, Cell, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';

export default function SkillChart({ matchedSkills = [], missingSkills = [] }) {
  const chartData = useMemo(() => {
    return [
      { category: 'Matched', count: matchedSkills.length, fill: '#10b981' },
      { category: 'Missing', count: missingSkills.length, fill: '#f43f5e' },
      { category: 'Total Required', count: matchedSkills.length + missingSkills.length, fill: '#8b5cf6' }
    ];
  }, [matchedSkills, missingSkills]);

  return (
    <div className="glass-card p-6 flex flex-col justify-between rounded-2xl w-full">
      <div className="mb-4">
        <h3 className="neon-text-cyan font-bold text-lg">Category Alignment Analysis</h3>
        <p className="text-xs text-secondary">Your matched skills vs. total skills required.</p>
      </div>
      
      <div className="w-full h-[280px]">
        <ResponsiveContainer width="100%" height="100%">
          <BarChart
            data={chartData}
            margin={{ top: 10, right: 10, left: -20, bottom: 0 }}
          >
            <CartesianGrid strokeDasharray="3 3" stroke="rgba(255, 255, 255, 0.05)" vertical={false} />
            <XAxis 
              dataKey="category" 
              stroke="var(--text-muted)" 
              fontSize={10} 
              tickLine={false} 
              axisLine={false}
              dy={10}
            />
            <YAxis 
              stroke="var(--text-muted)" 
              fontSize={10} 
              tickLine={false} 
              axisLine={false}
              allowDecimals={false}
            />
            <Tooltip 
              cursor={{ fill: 'rgba(255,255,255,0.02)' }} 
              contentStyle={{ 
                background: '#0d0d21', 
                border: '1px solid rgba(255,255,255,0.1)', 
                borderRadius: '12px', 
                color: '#fff',
                fontFamily: 'DM Sans, sans-serif',
                fontSize: '12px'
              }} 
            />
            <Bar dataKey="count" radius={[8, 8, 0, 0]}>
              {chartData.map((entry, index) => (
                <Cell key={`cell-${index}`} fill={entry.fill} />
              ))}
            </Bar>
          </BarChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
}
