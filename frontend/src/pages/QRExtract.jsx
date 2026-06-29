import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { decodeQRCode, decryptQRMessage } from '../services';
import UploadCard from '../components/dashboard/UploadCard';
import PasswordCard from '../components/dashboard/PasswordCard';
import ActionCard from '../components/dashboard/ActionCard';
import Card from '../components/common/Card';

const QRExtract = () => {
  const [file, setFile] = useState(null);
  const [password, setPassword] = useState('');
  const [isProcessing, setIsProcessing] = useState(false);
  const [decryptedMessage, setDecryptedMessage] = useState('');
  const [error, setError] = useState('');
  const [messageId, setMessageId] = useState('');
  const [status, setStatus] = useState('ready');

  const handleDecode = async () => {
    setIsProcessing(true);
    setStatus('processing');
    setError('');
    
    try {
      if (!file) {
        throw new Error('Please upload a QR code image');
      }
      
      // Validate file is an image
      if (!file.type.startsWith('image/')) {
        throw new Error('Only image files are supported (PNG, JPG, JPEG)');
      }
      
      const decodeResponse = await decodeQRCode(file);
      
      if (!decodeResponse.success) {
        throw new Error('QR code decoding failed');
      }
      
      setMessageId(decodeResponse.message_id);
      setStatus('decoded');
      
    } catch (err) {
      console.error('QR decode error:', err);
      setError(err.message || 'Failed to decode QR code. Please try again.');
      setStatus('error');
    } finally {
      setIsProcessing(false);
    }
  };

  const handleDecrypt = async () => {
    setIsProcessing(true);
    setStatus('decrypting');
    setError('');
    
    try {
      if (!messageId) {
        throw new Error('No message ID available. Please decode a QR code first.');
      }
      
      const decryptResponse = await decryptQRMessage(messageId, password);
      
      if (!decryptResponse.success) {
        throw new Error('Decryption failed. Please check your password and try again.');
      }
      
      setDecryptedMessage(decryptResponse.message);
      setStatus('success');
      
    } catch (err) {
      console.error('QR decryption error:', err);
      setError(err.message || 'Failed to decrypt message. Please try again.');
      setStatus('error');
    } finally {
      setIsProcessing(false);
    }
  };

  const handleReset = () => {
    setFile(null);
    setPassword('');
    setDecryptedMessage('');
    setError('');
    setMessageId('');
    setStatus('ready');
  };

  const isDecodeFormValid = file && !isProcessing && status === 'ready';
  const isDecryptFormValid = password && !isProcessing && status === 'decoded';

  return (
    <div className="max-w-7xl mx-auto">
      {/* Header */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        className="mb-8"
      >
        <h1 className="text-3xl font-bold text-white mb-2">Decrypt QR Code</h1>
        <p className="text-gray-400">Upload or scan a QR code to reveal the encrypted message</p>
      </motion.div>

      <div className="space-y-4">
        {/* Row 1: Upload & Action */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-4">
          <UploadCard
            file={file}
            onFileSelect={setFile}
            label="Upload QR Code Image"
            accept="image/*"
          />

          {status === 'ready' || status === 'processing' ? (
            <ActionCard
              actionType="extract"
              disabled={!isDecodeFormValid}
              loading={isProcessing}
              onAction={handleDecode}
              status={status}
              buttonText="Decode QR Code"
            />
          ) : status === 'decoded' || status === 'decrypting' ? (
            <ActionCard
              actionType="extract"
              disabled={!isDecryptFormValid}
              loading={isProcessing}
              onAction={handleDecrypt}
              status={status}
              buttonText="Decrypt Message"
            />
          ) : (
            <Card variant="default" className="p-6">
              <div className="text-center">
                <p className="text-gray-400 mb-4">
                  {status === 'success' ? 'Message decrypted successfully' : 'Ready to decode'}
                </p>
                <button
                  onClick={handleReset}
                  className="px-6 py-3 bg-slate-700 hover:bg-slate-600 text-white rounded-lg transition"
                >
                  Start Over
                </button>
              </div>
            </Card>
          )}
        </div>

        {/* Row 2: Password & Message Display */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-4">
          {status === 'decoded' || status === 'decrypting' || status === 'success' ? (
            <PasswordCard
              password={password}
              onChange={(e) => setPassword(e.target.value)}
              label="Decryption Password"
              placeholder="Enter the password used to encrypt"
              showStrength={false}
            />
          ) : (
            <Card variant="default" className="p-6">
              <h3 className="text-lg font-semibold text-white mb-4">How It Works</h3>
              <ol className="text-gray-400 text-sm space-y-2 list-decimal list-inside">
                <li>Upload a QR code image or scan with your camera</li>
                <li>QR code is decoded to extract the secure URL</li>
                <li>Message ID is extracted from the URL</li>
                <li>Enter the password used to encrypt the message</li>
                <li>Encrypted data is retrieved from the server</li>
                <li>Message is decrypted using AES-256-GCM</li>
              </ol>
            </Card>
          )}

          <Card variant="bordered" className="p-6">
            <div className="flex items-center justify-between mb-4">
              <h3 className="text-lg font-semibold text-white">
                {status === 'success' ? 'Decrypted Message' : 'Message Status'}
              </h3>

              {decryptedMessage && (
                <button
                  onClick={() => navigator.clipboard.writeText(decryptedMessage)}
                  className="px-3 py-2 rounded-lg bg-cyan-500/20 text-cyan-400 hover:bg-cyan-500/30 transition"
                >
                  Copy
                </button>
              )}
            </div>

            {messageId && status !== 'ready' && (
              <div className="mb-4 p-3 bg-slate-900/50 rounded-lg">
                <p className="text-gray-400 text-xs mb-1">Message ID</p>
                <p className="text-cyber-accent font-mono text-sm">{messageId}</p>
              </div>
            )}

            <textarea
              readOnly
              value={decryptedMessage}
              placeholder={
                status === 'ready' 
                  ? 'The decrypted message will appear here...' 
                  : status === 'processing' || status === 'decrypting'
                  ? 'Processing...'
                  : status === 'decoded'
                  ? 'Enter password to decrypt the message'
                  : 'Decrypted message will appear here'
              }
              className="
                w-full
                h-56
                rounded-xl
                bg-slate-900/50
                border
                border-slate-700
                p-4
                text-white
                resize-none
                focus:outline-none
              "
            />
          </Card>
        </div>

        {/* Error */}
        {error && (
          <motion.div
            initial={{ opacity: 0, y: -10 }}
            animate={{ opacity: 1, y: 0 }}
          >
            <Card
              variant="bordered"
              className="bg-red-500/10 border-red-500/30 p-6"
            >
              <div className="flex items-center space-x-3">
                <div className="w-2 h-2 rounded-full bg-red-500" />
                <span className="text-red-400 text-sm">
                  {error}
                </span>
              </div>
            </Card>
          </motion.div>
        )}
      </div>
    </div>
  );
};

export default QRExtract;
