import React from 'react';
import { motion } from 'framer-motion';
import { MessageSquare, AlertCircle } from 'lucide-react';
import Card from '../common/Card';
import Textarea from '../common/Textarea';

/**
 * MessageCard - Compact message input with capacity indicator
 * @param {string} message - Message value
 * @param {function} onChange - Change handler
 * @param {string} label - Card label
 * @param {string} placeholder - Placeholder text
 * @param {number} maxLength - Maximum character length
 * @param {number} availableKB - Available capacity in KB
 */
const MessageCard = ({ 
  message, 
  onChange, 
  label = 'Secret Message', 
  placeholder = 'Type your confidential message here...',
  maxLength = 10000,
  availableKB = 0
}) => {
  const isNearLimit = message?.length >= maxLength * 0.9;
  const isAtLimit = message?.length >= maxLength;

  return (
    // <Card variant="default" className="flex flex-col">
    <Card variant="default" className="flex flex-col h-fit">
      <div className="flex items-center justify-between mb-3">
        <div className="flex items-center space-x-2">
          <MessageSquare className="w-4 h-4 text-cyber-pink" />
          <h3 className="text-sm font-semibold text-white">{label}</h3>
        </div>
        {isAtLimit && (
          <div className="flex items-center space-x-1 text-red-400">
            <AlertCircle className="w-3 h-3" />
            <span className="text-xs font-medium">Limit reached</span>
          </div>
        )}
      </div>

      <Textarea
        value={message}
        onChange={onChange}
        placeholder={placeholder}
        rows={6}
        maxLength={maxLength}
        error={isAtLimit ? 'Maximum character limit reached' : ''}
        className="flex-grow"
      />
    </Card>
  );
};

export default MessageCard;
