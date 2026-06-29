import React from 'react';
import { motion } from 'framer-motion';
import { Lock, ShieldCheck } from 'lucide-react';
import Card from '../common/Card';
import PasswordInput from '../common/PasswordInput';

/**
 * PasswordCard - Compact password input with security requirements
 * @param {string} password - Password value
 * @param {function} onChange - Change handler
 * @param {string} label - Card label
 * @param {string} placeholder - Placeholder text
 */
const PasswordCard = ({ password, onChange, label = 'Encryption Password', placeholder = 'Enter a strong password' }) => {
  const requirements = [
    { text: '8+ chars', met: password?.length >= 8 },
    { text: '12+ chars', met: password?.length >= 12 },
    { text: 'Uppercase', met: /[A-Z]/.test(password) },
    { text: 'Lowercase', met: /[a-z]/.test(password) },
    { text: 'Number', met: /\d/.test(password) },
    { text: 'Special', met: /[!@#$%^&*(),.?":{}|<>]/.test(password) },
  ];

  const metCount = requirements.filter(r => r.met).length;

  return (
    <Card variant="default">
      <div className="flex items-center space-x-2 mb-3">
        <Lock className="w-4 h-4 text-cyber-purple" />
        <h3 className="text-sm font-semibold text-white">{label}</h3>
        {password && (
          <span className={`text-xs font-medium ${metCount >= 4 ? 'text-cyber-green' : 'text-yellow-400'}`}>
            {metCount}/6
          </span>
        )}
      </div>

      <PasswordInput
        value={password}
        onChange={onChange}
        placeholder={placeholder}
        showStrength={true}
      />

      {password && (
        <motion.div
          initial={{ opacity: 0, y: -5 }}
          animate={{ opacity: 1, y: 0 }}
          className="mt-3 grid grid-cols-3 gap-2"
        >
          {requirements.map((req, index) => (
            <motion.div
              key={index}
              initial={{ opacity: 0, scale: 0.9 }}
              animate={{ opacity: 1, scale: 1 }}
              transition={{ delay: index * 0.03 }}
              className={`flex items-center space-x-1 text-xs p-1.5 rounded ${
                req.met ? 'bg-cyber-green/10 text-cyber-green' : 'bg-slate-900/50 text-gray-600'
              }`}
            >
              {req.met ? (
                <ShieldCheck className="w-3 h-3 flex-shrink-0" />
              ) : (
                <div className="w-3 h-3 rounded-full border border-slate-600 flex-shrink-0" />
              )}
              <span className="truncate">{req.text}</span>
            </motion.div>
          ))}
        </motion.div>
      )}
    </Card>
  );
};

export default PasswordCard;
