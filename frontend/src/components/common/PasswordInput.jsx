import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { Eye, EyeOff, Lock } from 'lucide-react';

/**
 * PasswordInput - Secure password input with visibility toggle and strength indicator
 * @param {string} label - Input label
 * @param {string} value - Input value
 * @param {function} onChange - Change handler
 * @param {string} placeholder - Placeholder text
 * @param {boolean} disabled - Disable input
 * @param {string} className - Additional CSS classes
 * @param {string} error - Error message
 * @param {boolean} showStrength - Show password strength indicator
 */
const PasswordInput = ({ 
  label, 
  value, 
  onChange, 
  placeholder = 'Enter password', 
  disabled = false,
  className = '',
  error = '',
  showStrength = true,
  ...props 
}) => {
  const [showPassword, setShowPassword] = useState(false);

  const calculateStrength = () => {
    if (!value) return { score: 0, label: 'No password', color: 'gray' };
    if (value.length < 8) return { score: 1, label: 'Weak', color: 'red' };
    if (value.length < 12) return { score: 2, label: 'Medium', color: 'yellow' };
    if (value.length < 16) return { score: 3, label: 'Strong', color: 'cyber-green' };
    return { score: 4, label: 'Very Strong', color: 'cyber-green' };
  };

  const strength = calculateStrength();

  return (
    <div className={`space-y-2 ${className}`}>
      {label && (
        <label className="block text-sm font-medium text-gray-300">
          {label}
        </label>
      )}
      <div className="relative">
        <div className="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400">
          <Lock className="w-5 h-5" />
        </div>
        <motion.input
          whileFocus={{ scale: 1.01 }}
          type={showPassword ? 'text' : 'password'}
          value={value}
          onChange={onChange}
          placeholder={placeholder}
          disabled={disabled}
          className={`
            w-full bg-slate-900/50 border rounded-xl px-4 py-3 pl-10 pr-12 text-white
            placeholder-gray-500 focus:outline-none transition-all duration-300
            ${error ? 'border-red-500/50 focus:border-red-500 focus:ring-2 focus:ring-red-500/20' : 'border-slate-700/50 focus:border-cyber-accent/50 focus:ring-2 focus:ring-cyber-accent/20'}
            ${disabled ? 'opacity-50 cursor-not-allowed' : ''}
          `}
          {...props}
        />
        <button
          type="button"
          onClick={() => setShowPassword(!showPassword)}
          disabled={disabled}
          className="absolute right-3 top-1/2 transform -translate-y-1/2 text-gray-400 hover:text-cyber-accent transition-colors disabled:opacity-50"
        >
          {showPassword ? <EyeOff className="w-5 h-5" /> : <Eye className="w-5 h-5" />}
        </button>
      </div>
      
      {showStrength && (
        <div className="space-y-2">
          <div className="flex justify-between items-center">
            <span className="text-xs text-gray-400">Password Strength</span>
            <span className={`text-xs font-medium text-${strength.color}`}>
              {strength.label}
            </span>
          </div>
          <div className="flex space-x-1">
            {[1, 2, 3, 4].map((i) => (
              <div
                key={i}
                className={`h-1.5 flex-1 rounded-full transition-all duration-300 ${
                  i <= strength.score
                    ? `bg-${strength.color === 'cyber-green' ? 'cyber-green' : strength.color}`
                    : 'bg-slate-700/50'
                }`}
              />
            ))}
          </div>
        </div>
      )}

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

export default PasswordInput;
