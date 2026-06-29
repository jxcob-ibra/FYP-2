import React from 'react';
import { motion } from 'framer-motion';
import Loader from './Loader';

/**
 * Button - Professional button with multiple variants
 * @param {React.ReactNode} children - Button content
 * @param {string} variant - Button variant: 'primary', 'secondary', 'outline', 'danger', 'ghost'
 * @param {string} size - Button size: 'sm', 'md', 'lg'
 * @param {boolean} loading - Show loading state
 * @param {boolean} disabled - Disable button
 * @param {string} className - Additional CSS classes
 * @param {React.ReactNode} icon - Icon to display
 * @param {string} loaderType - Type of loader when loading
 */
const Button = ({ 
  children, 
  variant = 'primary', 
  size = 'md', 
  loading = false, 
  disabled = false,
  className = '',
  icon: Icon,
  loaderType = 'processing',
  ...props 
}) => {
  const baseStyles = 'font-semibold rounded-xl transition-all duration-300 flex items-center justify-center space-x-2';
  
  const sizes = {
    sm: 'px-4 py-2 text-sm',
    md: 'px-6 py-3 text-base',
    lg: 'px-8 py-4 text-lg'
  };

  const variants = {
    primary: 'bg-gradient-to-r from-cyber-accent to-cyber-purple text-cyber-darker hover:opacity-90 shadow-lg shadow-cyber-accent/20',
    secondary: 'bg-slate-800/50 border border-slate-600/50 text-white hover:bg-slate-700/50',
    outline: 'border-2 border-cyber-accent text-cyber-accent hover:bg-cyber-accent/10',
    danger: 'bg-gradient-to-r from-red-500 to-pink-500 text-white hover:opacity-90 shadow-lg shadow-red-500/20',
    ghost: 'text-gray-400 hover:text-white hover:bg-white/5'
  };

  return (
    <motion.button
      whileHover={!disabled && !loading ? { scale: 1.02 } : {}}
      whileTap={!disabled && !loading ? { scale: 0.98 } : {}}
      disabled={disabled || loading}
      className={`${baseStyles} ${sizes[size]} ${variants[variant]} ${disabled ? 'opacity-50 cursor-not-allowed' : ''} ${className}`}
      {...props}
    >
      {loading ? (
        <>
          <Loader type={loaderType} size={size === 'lg' ? 'md' : 'sm'} />
          <span>Processing...</span>
        </>
      ) : (
        <>
          {Icon && <Icon className="w-5 h-5" />}
          {children}
        </>
      )}
    </motion.button>
  );
};

export default Button;
