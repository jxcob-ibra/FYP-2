import React from 'react';
import { motion } from 'framer-motion';
import { CheckCircle, AlertCircle, Clock, XCircle, Shield } from 'lucide-react';

/**
 * StatusBadge - Displays status indicators with icons and colors
 * @param {string} status - Status type: 'ready', 'uploading', 'processing', 'success', 'failed', 'error'
 * @param {string} label - Text label to display
 * @param {string} className - Additional CSS classes
 */
const StatusBadge = ({ status, label, className = '' }) => {
  const statusConfig = {
    ready: {
      icon: Shield,
      color: 'text-cyber-accent',
      bgColor: 'bg-cyber-accent/10',
      borderColor: 'border-cyber-accent/30'
    },
    uploading: {
      icon: Clock,
      color: 'text-yellow-400',
      bgColor: 'bg-yellow-400/10',
      borderColor: 'border-yellow-400/30'
    },
    processing: {
      icon: Clock,
      color: 'text-cyber-purple',
      bgColor: 'bg-cyber-purple/10',
      borderColor: 'border-cyber-purple/30'
    },
    success: {
      icon: CheckCircle,
      color: 'text-cyber-green',
      bgColor: 'bg-cyber-green/10',
      borderColor: 'border-cyber-green/30'
    },
    failed: {
      icon: XCircle,
      color: 'text-red-400',
      bgColor: 'bg-red-400/10',
      borderColor: 'border-red-400/30'
    },
    error: {
      icon: AlertCircle,
      color: 'text-red-400',
      bgColor: 'bg-red-400/10',
      borderColor: 'border-red-400/30'
    }
  };

  const config = statusConfig[status] || statusConfig.ready;
  const Icon = config.icon;

  return (
    <motion.div
      initial={{ opacity: 0, scale: 0.9 }}
      animate={{ opacity: 1, scale: 1 }}
      className={`
        inline-flex items-center space-x-2 px-3 py-1.5 rounded-lg border
        ${config.bgColor} ${config.borderColor} ${config.color} ${className}
      `}
    >
      <Icon className="w-4 h-4" />
      <span className="text-sm font-medium">{label}</span>
    </motion.div>
  );
};

export default StatusBadge;
