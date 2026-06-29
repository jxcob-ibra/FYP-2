import React from 'react';
import { motion } from 'framer-motion';

/**
 * Input - Professional input field with focus states
 * @param {string} label - Input label
 * @param {string} value - Input value
 * @param {function} onChange - Change handler
 * @param {string} placeholder - Placeholder text
 * @param {string} type - Input type
 * @param {boolean} disabled - Disable input
 * @param {string} className - Additional CSS classes
 * @param {React.ReactNode} icon - Icon to display
 * @param {string} error - Error message
 */
const Input = ({ 
  label, 
  value, 
  onChange, 
  placeholder = '', 
  type = 'text',
  disabled = false,
  className = '',
  icon: Icon,
  error = '',
  ...props 
}) => {
  return (
    <div className={`space-y-2 ${className}`}>
      {label && (
        <label className="block text-sm font-medium text-gray-300">
          {label}
        </label>
      )}
      <div className="relative">
        {Icon && (
          <div className="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400">
            <Icon className="w-5 h-5" />
          </div>
        )}
        <motion.input
          whileFocus={{ scale: 1.01 }}
          type={type}
          value={value}
          onChange={onChange}
          placeholder={placeholder}
          disabled={disabled}
          className={`
            w-full bg-slate-900/50 border rounded-xl px-4 py-3 text-white
            placeholder-gray-500 focus:outline-none transition-all duration-300
            ${Icon ? 'pl-10' : 'pl-4'}
            ${error ? 'border-red-500/50 focus:border-red-500 focus:ring-2 focus:ring-red-500/20' : 'border-slate-700/50 focus:border-cyber-accent/50 focus:ring-2 focus:ring-cyber-accent/20'}
            ${disabled ? 'opacity-50 cursor-not-allowed' : ''}
          `}
          {...props}
        />
      </div>
      {error && (
        <motion.p
          initial={{ opacity: 0, y: -5 }}
          animate={{ opacity: 1, y: 0 }}
          className="text-sm text-red-400"
        >
          {error}
        </motion.p>
      )}
    </div>
  );
};

export default Input;
