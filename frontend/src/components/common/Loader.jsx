import React from 'react';
import { motion } from 'framer-motion';
import { Lock, Unlock, Shield } from 'lucide-react';

/**
 * Loader - Professional loading spinner with icon
 * @param {string} type - Type of loader: 'encrypt', 'decrypt', 'processing'
 * @param {string} size - Size: 'sm', 'md', 'lg'
 * @param {string} className - Additional CSS classes
 */
const Loader = ({ type = 'processing', size = 'md', className = '' }) => {
  const sizeClasses = {
    sm: 'w-4 h-4',
    md: 'w-6 h-6',
    lg: 'w-8 h-8'
  };

  const icons = {
    encrypt: Lock,
    decrypt: Unlock,
    processing: Shield
  };

  const Icon = icons[type] || icons.processing;

  return (
    <motion.div
      animate={{ rotate: 360 }}
      transition={{ duration: 1, repeat: Infinity, ease: "linear" }}
      className={`${sizeClasses[size]} ${className}`}
    >
      <Icon className="w-full h-full text-cyber-accent" />
    </motion.div>
  );
};

export default Loader;
