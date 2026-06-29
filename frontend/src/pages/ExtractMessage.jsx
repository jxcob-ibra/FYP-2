import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { decryptMessage, extractMessage, encryptionService } from '../services';
import UploadCard from '../components/dashboard/UploadCard';
import PasswordCard from '../components/dashboard/PasswordCard';
import ActionCard from '../components/dashboard/ActionCard';
import Card from '../components/common/Card';

const ExtractMessage = () => {
  const [file, setFile] = useState(null);
  const [password, setPassword] = useState('');
  const [isProcessing, setIsProcessing] = useState(false);
  const [extractedMessage, setExtractedMessage] = useState('');
  const [error, setError] = useState('');
  const [decryptionData, setDecryptionData] = useState(null);
  const [stegoData, setStegoData] = useState(null);
  const [status, setStatus] = useState('ready');

  const handleExtract = async () => {
    setIsProcessing(true);
    setStatus('processing');
    setError('');
    
    try {
      if (!file) {
        throw new Error('Please upload a stego image file');
      }
      
      // Validate file is an image
      if (!file.type.startsWith('image/')) {
        throw new Error('Only image files are supported (PNG, JPG, JPEG, HEIC)');
      }
      
      const stegoResponse = await extractMessage(file);
      
      if (!stegoResponse.success) {
        throw new Error('Steganography extraction failed');
      }
      
      setStegoData(stegoResponse);
      
      const { encryptedData, salt, iv } = stegoResponse;
      
      if (!salt || !iv) {
        throw new Error('This image was encrypted with an older version. Please provide salt and IV manually.');
      }
      
      const decryptResponse = await decryptMessage(
        encryptedData,
        password,
        salt,
        iv
      );
      
      if (!decryptResponse.success) {
        throw new Error('Decryption failed. Please check your password and try again.');
      }
      
      encryptionService.setDecryptionData(decryptResponse);
      
      const debugInfo = encryptionService.generateDebugInfo({
        ...decryptResponse,
        ciphertext: encryptedData,
        salt,
        iv,
        originalMessage: decryptResponse.message
      }, password);
      
      setDecryptionData(debugInfo);
      setExtractedMessage(decryptResponse.message);
      setStatus('success');
      
    } catch (err) {
      console.error('Extraction/Decryption error:', err);
      setError(err.message || 'Failed to extract and decrypt message. Please try again.');
      setStatus('error');
    } finally {
      setIsProcessing(false);
    }
  };

  const handleReset = () => {
  setFile(null);
  setPassword('');
  setExtractedMessage('');
  setError('');
  setDecryptionData(null);
  setStegoData(null);
  setStatus('ready');
  encryptionService.clearDecryptionData();
  };


  const isFormValid = file && password && !isProcessing;

  return (
    <div className="max-w-7xl mx-auto">
      {/* Header */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        className="mb-8"
      >
        <h1 className="text-3xl font-bold text-white mb-2">Extract Message from Image</h1>
        <p className="text-gray-400">Reveal hidden messages from encrypted images</p>
      </motion.div>


      <div className="space-y-4">

        {/* Row 1: Upload & Action */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-4">
        <UploadCard
        file={file}
        onFileSelect={setFile}
        label="Upload Stego Image"
        accept="image/*"
        />

        <ActionCard
        actionType="extract"
        disabled={!isFormValid}
        loading={isProcessing}
        onAction={handleExtract}
        status={status}
        />
        </div>

        {/* Row 2: Password & Security Note */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-4">
          <PasswordCard
          password={password}
          onChange={(e) => setPassword(e.target.value)}
          label="Decryption Password"
          placeholder="Enter the password used to encrypt"
          showStrength={false}
          />

        <Card variant="bordered" className="p-6">
          <div className="flex items-center justify-between mb-4">
            <h3 className="text-lg font-semibold text-white">
              Extracted Message
            </h3>

            {extractedMessage && (
              <button
                onClick={() => navigator.clipboard.writeText(extractedMessage)}
                className="px-3 py-2 rounded-lg bg-cyan-500/20 text-cyan-400 hover:bg-cyan-500/30 transition"
              >
                Copy
              </button>
            )}
          </div>

          <textarea
            readOnly
            value={extractedMessage}
            placeholder="The extracted message will appear here after successful extraction..."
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

export default ExtractMessage;
