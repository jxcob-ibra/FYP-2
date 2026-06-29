import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { CheckCircle, Download, Copy, RefreshCw, FileText, Shield, Clock, HardDrive } from 'lucide-react';
import Card from '../common/Card';
import Button from '../common/Button';
import StatusBadge from '../common/StatusBadge';

/**
 * ResultCard - Displays operation results with download/copy options
 * @param {boolean} show - Show result card
 * @param {string} type - Result type: 'embed' or 'extract'
 * @param {object} data - Result data (message, statistics, etc.)
 * @param {function} onDownload - Download handler
 * @param {function} onReset - Reset handler
 * @param {function} onCopy - Copy handler (for extract)
 */
const ResultCard = ({ 
  show = false, 
  type = 'embed', 
  data = {}, 
  onDownload, 
  onReset,
  onCopy
}) => {
  const [copied, setCopied] = useState(false);

  if (!show) return null;

  const isEmbed = type === 'embed';

  const handleCopy = async () => {
    if (data.message) {
      await navigator.clipboard.writeText(data.message);
      setCopied(true);
      setTimeout(() => setCopied(false), 2000);
    }
  };

  const stats = isEmbed ? [
    { icon: Shield, label: 'Algorithm', value: data.algorithm || 'AES-256-GCM', color: 'cyber-accent' },
    { icon: Shield, label: 'KDF', value: data.kdf || 'Argon2id', color: 'cyber-purple' },
    { icon: HardDrive, label: 'Message Length', value: `${data.messageLength || 0} chars`, color: 'cyber-green' },
    { icon: Clock, label: 'Processing Time', value: `${data.processingTime || 'N/A'}s`, color: 'cyber-pink' },
  ] : [
    { icon: HardDrive, label: 'Message Length', value: `${data.messageLength || 0} chars`, color: 'cyber-accent' },
    { icon: Shield, label: 'Algorithm', value: data.algorithm || 'AES-256-GCM', color: 'cyber-purple' },
    { icon: CheckCircle, label: 'Status', value: 'Extracted & Decrypted', color: 'cyber-green' },
  ];

  return (
    <motion.div
      initial={{ opacity: 0, scale: 0.95 }}
      animate={{ opacity: 1, scale: 1 }}
      transition={{ duration: 0.3 }}
      className="col-span-full lg:col-span-2"
    >
      <Card variant="default" className="text-center py-8">
        {/* Success Icon */}
        <motion.div
          initial={{ scale: 0 }}
          animate={{ scale: 1 }}
          transition={{ delay: 0.1, type: "spring", stiffness: 200 }}
          className="w-20 h-20 mx-auto mb-6 rounded-full bg-cyber-green/10 flex items-center justify-center"
        >
          <CheckCircle className="w-10 h-10 text-cyber-green" />
        </motion.div>

        {/* Title */}
        <h2 className="text-2xl font-bold text-white mb-2">
          {isEmbed ? 'Message Hidden Successfully!' : 'Message Extracted Successfully!'}
        </h2>
        <p className="text-gray-400 mb-6">
          {isEmbed 
            ? 'Your secret message has been encrypted and securely hidden inside the file.'
            : 'The hidden message has been extracted and decrypted successfully.'}
        </p>

        {/* Message Display (for extract) */}
        {!isEmbed && data.message && (
          <div className="mb-6 bg-slate-900/50 rounded-xl p-4 border border-slate-800/50 max-w-2xl mx-auto">
            <div className="flex items-center justify-between mb-3">
              <div className="flex items-center space-x-2">
                <FileText className="w-5 h-5 text-cyber-accent" />
                <span className="text-white font-medium">Extracted Message</span>
              </div>
              <Button
                variant="secondary"
                size="sm"
                onClick={handleCopy}
                className="px-3 py-1.5 text-xs"
              >
                {copied ? 'Copied!' : <><Copy className="w-3 h-3 mr-1" />Copy</>}
              </Button>
            </div>
            <div className="bg-black/30 rounded-lg p-4 max-h-48 overflow-y-auto">
              <p className="text-gray-300 whitespace-pre-wrap text-sm text-left">{data.message}</p>
            </div>
          </div>
        )}

        {/* Statistics */}
        <div className="grid grid-cols-2 md:grid-cols-4 gap-3 mb-6 max-w-3xl mx-auto">
          {stats.map((stat, index) => (
            <motion.div
              key={stat.label}
              initial={{ opacity: 0, y: 10 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.2 + index * 0.05 }}
              className="bg-slate-900/50 rounded-lg p-3 border border-slate-800/50"
            >
              <stat.icon className={`w-4 h-4 text-${stat.color} mx-auto mb-2`} />
              <div className="text-xs text-gray-500 mb-1">{stat.label}</div>
              <div className="text-white font-medium text-sm">{stat.value}</div>
            </motion.div>
          ))}
        </div>

        {/* Steganography Stats (if available) */}
        {data.stegoStats && (
          <div className="mb-6 bg-slate-900/30 rounded-xl p-4 border border-slate-800/30 max-w-2xl mx-auto">
            <div className="text-sm text-gray-400 font-medium mb-3">Steganography Information</div>
            <div className="grid grid-cols-2 gap-3 text-xs">
              <div>
                <div className="text-gray-500">Edge Pixels</div>
                <div className="text-white">{data.stegoStats.edgePixels || 'N/A'}</div>
              </div>
              <div>
                <div className="text-gray-500">Payload Size</div>
                <div className="text-white">{data.stegoStats.payloadSize || 'N/A'} bytes</div>
              </div>
              <div>
                <div className="text-gray-500">Extraction Method</div>
                <div className="text-white">{data.stegoStats.extractionMethod || 'Edge-Based LSB'}</div>
              </div>
              <div>
                <div className="text-gray-500">Original Format</div>
                <div className="text-white">{data.stegoStats.originalFormat || 'N/A'}</div>
              </div>
            </div>
          </div>
        )}

        {/* Action Buttons */}
        <div className="flex flex-col sm:flex-row gap-3 justify-center">
          {isEmbed && onDownload && (
            <Button
              variant="primary"
              onClick={onDownload}
              icon={Download}
            >
              Download Stego Image
            </Button>
          )}
          <Button
            variant="secondary"
            onClick={onReset}
            icon={RefreshCw}
          >
            {isEmbed ? 'Hide Another Message' : 'Extract Another Message'}
          </Button>
        </div>
      </Card>
    </motion.div>
  );
};

export default ResultCard;
