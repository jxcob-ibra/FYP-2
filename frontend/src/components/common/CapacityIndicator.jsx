import React from 'react';
import { motion } from 'framer-motion';
import { HardDrive } from 'lucide-react';

/**
 * CapacityIndicator - Displays message capacity and remaining space
 * @param {number} used - Number of characters used
 * @param {number} total - Maximum capacity
 * @param {number} availableKB - Available space in KB
 */
const CapacityIndicator = ({ used = 0, total = 10000, availableKB = 0 }) => {
  const percentage = Math.min((used / total) * 100, 100);
  const remaining = total - used;

  const getColor = () => {
    if (percentage < 50) return 'cyber-green';
    if (percentage < 80) return 'cyber-accent';
    if (percentage < 95) return 'yellow-400';
    return 'red-400';
  };

  const color = getColor();

  return (
    <div className="space-y-2">
      <div className="flex justify-between items-center text-sm">
        <div className="flex items-center space-x-2 text-gray-400">
          <HardDrive className="w-4 h-4" />
          <span>Capacity</span>
        </div>
        <div className="flex items-center space-x-3">
          <span className={`font-medium text-${color}`}>
            {remaining.toLocaleString()} chars remaining
          </span>
          <span className="text-gray-500">
            (~{availableKB} KB available)
          </span>
        </div>
      </div>
      
      <div className="relative h-2 bg-white/10 rounded-full overflow-hidden">
        <motion.div
          initial={{ width: 0 }}
          animate={{ width: `${percentage}%` }}
          transition={{ duration: 0.3 }}
          className={`absolute top-0 left-0 h-full bg-${color} rounded-full`}
        />
      </div>
      
      <div className="flex justify-between text-xs text-gray-500">
        <span>{used.toLocaleString()} used</span>
        <span>{total.toLocaleString()} max</span>
      </div>
    </div>
  );
};

export default CapacityIndicator;
