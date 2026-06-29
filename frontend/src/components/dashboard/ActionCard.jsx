import React from 'react';
import { motion } from 'framer-motion';
import { Lock, Unlock, Shield } from 'lucide-react';
import Card from '../common/Card';
import Button from '../common/Button';
import StatusBadge from '../common/StatusBadge';

/**
 * ActionCard - Primary action button with status display
 * @param {string} actionType - Type of action: 'embed' or 'extract'
 * @param {boolean} disabled - Disable button
 * @param {boolean} loading - Show loading state
 * @param {function} onAction - Action handler
 * @param {string} status - Current status
 */
const ActionCard = ({ 
  actionType = 'embed', 
  disabled = false, 
  loading = false, 
  onAction,
  status = 'ready'
}) => {
  const isEmbed = actionType === 'embed';

  const config = {
    embed: {
      icon: Lock,
      label: 'Embed Message',
      loadingLabel: 'Encrypting & Embedding...',
      loaderType: 'encrypt',
      description: 'Encrypt your message and hide it securely in the media file'
    },
    extract: {
      icon: Unlock,
      label: 'Extract Message',
      loadingLabel: 'Extracting & Decrypting...',
      loaderType: 'decrypt',
      description: 'Extract and decrypt the hidden message from the media file'
    }
  };

  const currentConfig = config[actionType];
  const Icon = currentConfig.icon;

  return (
    // <Card variant="default" className="h-full">
    <Card variant="default" className="h-full flex flex-col justify-between">
      <div className="flex items-center justify-between mb-4">
        <div className="flex items-center space-x-2">
          <Shield className="w-5 h-5 text-cyber-green" />
          <h3 className="text-lg font-semibold text-white">Action</h3>
        </div>
        <StatusBadge status={status} label={status.charAt(0).toUpperCase() + status.slice(1)} />
      </div>

      {/* <div className="space-y-4"> */}
      <div className="flex flex-col gap-4">
        <div className="bg-slate-900/50 rounded-lg p-4 border border-slate-800/50">
          <p className="text-sm text-gray-400">{currentConfig.description}</p>
        </div>

        <Button
          variant="primary"
          size="lg"
          loading={loading}
          disabled={disabled}
          loaderType={currentConfig.loaderType}
          onClick={onAction}
          className="w-full"
          icon={Icon}
        >
          {loading ? currentConfig.loadingLabel : currentConfig.label}
        </Button>

        {disabled && !loading && (
          <motion.div
            initial={{ opacity: 0, y: -10 }}
            animate={{ opacity: 1, y: 0 }}
            className="bg-yellow-400/10 rounded-lg p-3 border border-yellow-400/30"
          >
            <p className="text-xs text-yellow-400 text-center">
              Please complete all required fields to proceed
            </p>
          </motion.div>
        )}
      </div>
    </Card>
  );
};

export default ActionCard;
