import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { createQRCode } from '../services';
import PasswordCard from '../components/dashboard/PasswordCard';
import MessageCard from '../components/dashboard/MessageCard';
import ActionCard from '../components/dashboard/ActionCard';
import Card from '../components/common/Card';

const QREmbed = () => {
  const [password, setPassword] = useState('');
  const [message, setMessage] = useState('');
  const [isProcessing, setIsProcessing] = useState(false);
  const [showSuccess, setShowSuccess] = useState(false);
  const [error, setError] = useState('');
  const [qrData, setQrData] = useState(null);

  const handleGenerateQR = async () => {
    setIsProcessing(true);
    setError('');
    
    try {
      const baseUrl = window.location.origin;
      
      const response = await createQRCode(message, password, baseUrl);
      
      if (!response.success) {
        throw new Error('QR code generation failed');
      }
      
      setQrData(response);
      setShowSuccess(true);
      
    } catch (err) {
      console.error('QR generation error:', err);
      setError(err.message || 'Failed to generate QR code. Please try again.');
    } finally {
      setIsProcessing(false);
    }
  };

  const handleDownloadQR = () => {
    try {
      const link = document.createElement('a');
      link.href = `data:image/png;base64,${qrData.qr_code}`;
      link.download = `secure_qr_${qrData.message_id}.png`;
      document.body.appendChild(link);
      link.click();
      document.body.removeChild(link);
    } catch (err) {
      console.error('Download error:', err);
      setError('Failed to download QR code. Please try again.');
    }
  };

  const handleReset = () => {
    setShowSuccess(false);
    setPassword('');
    setMessage('');
    setQrData(null);
    setError('');
  };

  const isFormValid = password && message && !isProcessing;

  return (
    <div className="max-w-7xl mx-auto">
      {/* Header */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        className="mb-6"
      >
        <h1 className="text-2xl font-bold text-white mb-1">Generate Secure QR Code</h1>
        <p className="text-gray-400 text-sm">Encrypt your message and generate a secure QR code</p>
      </motion.div>

      {showSuccess ? (
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          className="space-y-4"
        >
          <Card variant="default" className="p-8">
            <div className="text-center">
              <h2 className="text-xl font-semibold text-white mb-4">QR Code Generated Successfully</h2>
              
              {/* QR Code Display */}
              <div className="inline-block bg-white p-4 rounded-xl mb-6">
                <img 
                  src={`data:image/png;base64,${qrData.qr_code}`} 
                  alt="Secure QR Code"
                  className="w-64 h-64"
                />
              </div>

              {/* Message ID */}
              <div className="mb-4">
                <p className="text-gray-400 text-sm mb-1">Message ID</p>
                <p className="text-cyber-accent font-mono">{qrData.message_id}</p>
              </div>

              {/* URL */}
              <div className="mb-6">
                <p className="text-gray-400 text-sm mb-1">QR Code URL</p>
                <p className="text-cyber-green font-mono text-sm break-all">{qrData.url}</p>
              </div>

              {/* Actions */}
              <div className="flex flex-col sm:flex-row gap-4 justify-center">
                <button
                  onClick={handleDownloadQR}
                  className="px-6 py-3 bg-cyber-accent hover:bg-cyber-accent/80 text-white rounded-lg transition"
                >
                  Download QR Code
                </button>
                <button
                  onClick={handleReset}
                  className="px-6 py-3 bg-slate-700 hover:bg-slate-600 text-white rounded-lg transition"
                >
                  Generate Another
                </button>
              </div>
            </div>
          </Card>

          {/* Security Note */}
          <Card variant="bordered" className="bg-cyber-green/5 border-cyber-green/20">
            <div className="flex items-start space-x-3">
              <div className="w-2 h-2 rounded-full bg-cyber-green mt-2" />
              <div>
                <h3 className="text-white font-semibold mb-2">Security Information</h3>
                <ul className="text-gray-400 text-sm space-y-1">
                  <li>• QR code contains only a secure URL, no sensitive data</li>
                  <li>• Encrypted message is stored securely on the server</li>
                  <li>• Uses AES-256-GCM encryption with Argon2id key derivation</li>
                  <li>• Share the QR code or URL with the recipient</li>
                </ul>
              </div>
            </div>
          </Card>
        </motion.div>
      ) : (
        <div className="space-y-4">
          {/* Row 1: Message */}
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-4">
            <MessageCard
              message={message}
              onChange={(e) => setMessage(e.target.value)}
              label="Secret Message"
              placeholder="Type your confidential message here..."
              maxLength={10000}
              availableKB={10000}
            />
            
            <div className="lg:col-span-1">
              <Card variant="default" className="p-6 h-full">
                <h3 className="text-lg font-semibold text-white mb-4">How It Works</h3>
                <ol className="text-gray-400 text-sm space-y-2 list-decimal list-inside">
                  <li>Enter your secret message and password</li>
                  <li>Message is encrypted using AES-256-GCM</li>
                  <li>Encrypted data is stored on the server</li>
                  <li>QR code is generated with a secure URL</li>
                  <li>Share QR code or URL with recipient</li>
                  <li>Recipient scans/uploads QR to decrypt</li>
                </ol>
              </Card>
            </div>
          </div>

          {/* Row 2: Password & Action */}
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-4">
            <PasswordCard
              password={password}
              onChange={(e) => setPassword(e.target.value)}
              label="Encryption Password"
              placeholder="Enter a strong password"
            />

            <ActionCard
              actionType="embed"
              disabled={!isFormValid}
              loading={isProcessing}
              onAction={handleGenerateQR}
              buttonText="Generate QR Code"
            />
          </div>

          {/* Error Display */}
          {error && (
            <motion.div
              initial={{ opacity: 0, y: -10 }}
              animate={{ opacity: 1, y: 0 }}
            >
              <Card variant="bordered" className="bg-red-500/10 border-red-500/30">
                <div className="flex items-center space-x-3">
                  <div className="w-2 h-2 rounded-full bg-red-500" />
                  <span className="text-red-400 text-sm">{error}</span>
                </div>
              </Card>
            </motion.div>
          )}
        </div>
      )}
    </div>
  );
};

export default QREmbed;
