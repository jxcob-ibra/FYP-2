import React from 'react';
import { motion } from 'framer-motion';

/**
 * Card - Professional card component with glass morphism effect
 * @param {React.ReactNode} children - Card content
 * @param {string} className - Additional CSS classes
 * @param {boolean} hover - Enable hover effect
 * @param {string} variant - Card variant: 'default', 'elevated', 'bordered'
 */
const Card = ({ children, className = '', hover = false, variant = 'default' }) => {
  const variants = {
    default: 'glass-card',
    elevated: 'bg-slate-900/50 backdrop-blur-xl border border-slate-700/50 shadow-2xl rounded-2xl',
    bordered: 'bg-slate-900/30 border border-slate-700/50 rounded-2xl'
  };

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.3 }}
      whileHover={hover ? { scale: 1.01, borderColor: 'rgba(0, 240, 255, 0.3)' } : {}}
      // className={`${variants[variant]} ${className}`}
      className={`${variants[variant]} p-4 ${className}`}
    >
      {children}
    </motion.div>
  );
};

export default Card;
