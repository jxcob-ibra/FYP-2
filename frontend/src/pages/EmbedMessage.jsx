import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { encryptMessage, embedMessage, downloadStegoImage, encryptionService } from '../services';
import UploadCard from '../components/dashboard/UploadCard';
import PasswordCard from '../components/dashboard/PasswordCard';
import MessageCard from '../components/dashboard/MessageCard';
import ActionCard from '../components/dashboard/ActionCard';
import ResultCard from '../components/dashboard/ResultCard';
import Card from '../components/common/Card';

const EmbedMessage = () => {
  const [file, setFile] = useState(null);
  const [password, setPassword] = useState('');
  const [message, setMessage] = useState('');
  const [isProcessing, setIsProcessing] = useState(false);
  const [showSuccess, setShowSuccess] = useState(false);
  const [error, setError] = useState('');
  const [encryptionData, setEncryptionData] = useState(null);
  const [stegoData, setStegoData] = useState(null);

  const handleEncrypt = async () => {
    setIsProcessing(true);
    setError('');
    
    try {
      const encryptionResponse = await encryptMessage(message, password);
      
      if (!encryptionResponse.success) {
        throw new Error('Encryption failed');
      }
      
      encryptionService.setEncryptionData(encryptionResponse);
      
      const debugInfo = encryptionService.generateDebugInfo({
        ...encryptionResponse,
        originalMessage: message
      }, password);
      
      setEncryptionData(debugInfo);
      
      if (!file) {
        throw new Error('Please upload an image file');
      }
      
      // Validate file is an image
      if (!file.type.startsWith('image/')) {
        throw new Error('Only image files are supported (PNG, JPG, JPEG, HEIC)');
      }
      
      const stegoResponse = await embedMessage(
        file,
        encryptionResponse.ciphertext,
        encryptionResponse.salt,
        encryptionResponse.iv,
        encryptionResponse.algorithm,
        encryptionResponse.kdf
      );
      
      if (!stegoResponse.success) {
        throw new Error('Steganography embedding failed');
      }
      
      setStegoData(stegoResponse);
      setShowSuccess(true);
      
    } catch (err) {
      console.error('Encryption/Steganography error:', err);
      setError(err.message || 'Failed to process message. Please try again.');
    } finally {
      setIsProcessing(false);
    }
  };

  const handleDownload = async () => {
    try {
      const blob = await downloadStegoImage(stegoData.fileName);
      const url = window.URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = stegoData.fileName;
      document.body.appendChild(a);
      a.click();
      window.URL.revokeObjectURL(url);
      document.body.removeChild(a);
    } catch (err) {
      console.error('Download error:', err);
      setError('Failed to download stego image. Please try again.');
    }
  };

  const handleReset = () => {
    setShowSuccess(false);
    setFile(null);
    setPassword('');
    setMessage('');
    setEncryptionData(null);
    setStegoData(null);
    setError('');
    encryptionService.clearEncryptionData();
  };

  const isFormValid = file && password && message && !isProcessing;

  return (
    <div className="max-w-7xl mx-auto">
      {/* Header */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        className="mb-6"
      >
        <h1 className="text-2xl font-bold text-white mb-1">Embed Message in Image</h1>
        <p className="text-gray-400 text-sm">Encrypt and hide your message securely inside an image</p>
      </motion.div>

      {showSuccess ? (
        <ResultCard
          show={showSuccess}
          type="embed"
          data={{
            algorithm: encryptionData?.encryptionAlgorithm || 'AES-256-GCM',
            kdf: encryptionData?.keyDerivationFunction || 'Argon2id',
            messageLength: message.length,
            processingTime: stegoData?.processingTime,
            isVideo: false,
            stegoStats: {
              edgePixels: stegoData?.statistics?.edgePixels,
              payloadSize: stegoData?.statistics?.payloadSize,
              extractionMethod: stegoData?.statistics?.embeddingMethod,
              originalFormat: stegoData?.originalFormat
            }
          }}
          onDownload={handleDownload}
          onReset={handleReset}
        />
      ) : (
        <div className="space-y-4">
          {/* Row 1: Upload & Message */}
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-4">
            <UploadCard
              file={file}
              onFileSelect={setFile}
              label="Upload Image File"
              accept="image/*"
            />
            
            <MessageCard
              message={message}
              onChange={(e) => setMessage(e.target.value)}
              label="Secret Message"
              placeholder="Type your confidential message here..."
              maxLength={10000}
              availableKB={file ? (file.size / 1024).toFixed(0) : 0}
            />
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
              onAction={handleEncrypt}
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

export default EmbedMessage;
