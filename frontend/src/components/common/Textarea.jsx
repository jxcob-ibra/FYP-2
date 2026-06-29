import React from 'react';
import { motion } from 'framer-motion';

/**
 * Textarea - Professional textarea with character counter
 * @param {string} label - Textarea label
 * @param {string} value - Textarea value
 * @param {function} onChange - Change handler
 * @param {string} placeholder - Placeholder text
 * @param {number} rows - Number of rows
 * @param {number} maxLength - Maximum character length
 * @param {boolean} disabled - Disable textarea
 * @param {string} className - Additional CSS classes
 * @param {string} error - Error message
 */
const Textarea = ({ 
  label, 
  value, 
  onChange, 
  placeholder = '', 
  rows = 4,
  maxLength = 10000,
  disabled = false,
  className = '',
  error = '',
  ...props 
}) => {
  const currentLength = value?.length || 0;

  return (
    <div className={`space-y-2 ${className}`}>
      {label && (
        <label className="block text-sm font-medium text-gray-300">
          {label}
        </label>
      )}
      <motion.textarea
        whileFocus={{ scale: 1.01 }}
        value={value}
        onChange={onChange}
        placeholder={placeholder}
        rows={rows}
        maxLength={maxLength}
        disabled={disabled}
        className={`
          w-full bg-slate-900/50 border rounded-xl px-4 py-3 text-white
          placeholder-gray-500 focus:outline-none transition-all duration-300 resize-none
          ${error ? 'border-red-500/50 focus:border-red-500 focus:ring-2 focus:ring-red-500/20' : 'border-slate-700/50 focus:border-cyber-accent/50 focus:ring-2 focus:ring-cyber-accent/20'}
          ${disabled ? 'opacity-50 cursor-not-allowed' : ''}
        `}
        {...props}
      />
      <div className="flex justify-between items-center">
        {error && (
          <motion.p
            initial={{ opacity: 0, y: -5 }}
            animate={{ opacity: 1, y: 0 }}
            className="text-sm text-red-400"
          >
            {error}
          </motion.p>
        )}
        <span className={`text-sm ${currentLength >= maxLength ? 'text-red-400' : 'text-gray-500'}`}>
          {currentLength.toLocaleString()} / {maxLength.toLocaleString()}
        </span>
      </div>
    </div>
  );
};

export default Textarea;
