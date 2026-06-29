import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { Upload, FileImage, CheckCircle } from 'lucide-react';
import Card from '../common/Card';

/**
 * UploadCard - Compact file upload component with drag-and-drop
 * @param {File} file - Selected file
 * @param {function} onFileSelect - File selection handler
 * @param {string} accept - Accepted file types
 * @param {string} label - Card label
 */
const UploadCard = ({ file, onFileSelect, accept = 'image/*', label = 'Upload Image' }) => {
  const [isDragging, setIsDragging] = useState(false);

  const handleDragOver = (e) => {
    e.preventDefault();
    setIsDragging(true);
  };

  const handleDragLeave = () => {
    setIsDragging(false);
  };

  const handleDrop = (e) => {
    e.preventDefault();
    setIsDragging(false);
    const droppedFile = e.dataTransfer.files[0];
    if (droppedFile) {
      onFileSelect?.(droppedFile);
    }
  };

  const handleFileChange = (e) => {
    const selectedFile = e.target.files[0];
    if (selectedFile) {
      onFileSelect?.(selectedFile);
    }
  };

  const handleRemove = () => {
    onFileSelect?.(null);
  };

  const getFileIcon = () => {
    if (!file) return Upload;
    return FileImage;
  };

  const getFileType = () => {
    if (!file) return 'No file selected';
    return 'Image';
  };

  const formatFileSize = (bytes) => {
    if (bytes === 0) return '0 Bytes';
    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return Math.round(bytes / Math.pow(k, i) * 100) / 100 + ' ' + sizes[i];
  };

  const Icon = getFileIcon();

  return (
    <Card variant="default" className="flex flex-col">
      <div className="flex items-center space-x-2 mb-3">
        <Upload className="w-4 h-4 text-cyber-accent" />
        <h3 className="text-sm font-semibold text-white">{label}</h3>
      </div>

      <motion.div
        whileHover={{ scale: 1.01 }}
        onDragOver={handleDragOver}
        onDragLeave={handleDragLeave}
        onDrop={handleDrop}
          className={`
            relative flex items-center justify-center
            border-2 border-dashed rounded-lg p-4 text-center transition-all duration-300
            h-[200px]
            ${isDragging
              ? 'border-cyber-accent bg-cyber-accent/10'
              : 'border-slate-700/50 hover:border-cyber-accent/50'}
            ${file ? 'border-cyber-green/50 bg-cyber-green/5' : ''}
          `}
      >
        <input
          type="file"
          accept={accept}
          onChange={handleFileChange}
          className="absolute inset-0 w-full h-full opacity-0 cursor-pointer"
        />
        
        {file ? (
          <div className="space-y-2">
            <div className="flex justify-center items-center space-x-2">
              <Icon className="w-8 h-8 text-cyber-green" />
              <CheckCircle className="w-4 h-4 text-cyber-green" />
            </div>
            <div className="space-y-1">
              <p className="text-white text-sm font-medium truncate">{file.name}</p>
              <div className="flex justify-center items-center space-x-2 text-xs text-gray-400">
                <span>{getFileType()}</span>
                <span>•</span>
                <span>{formatFileSize(file.size)}</span>
              </div>
            </div>
            <button
              onClick={(e) => {
                e.preventDefault();
                handleRemove();
              }}
              className="text-red-400 hover:text-red-300 text-xs font-medium transition-colors"
            >
              Remove
            </button>
          </div>
        ) : (
          <div className="space-y-2">
            <div className="flex justify-center">
              <motion.div
                animate={{ y: [0, -5, 0] }}
                transition={{ duration: 2, repeat: Infinity }}
              >
                <Upload className="w-8 h-8 text-cyber-accent" />
              </motion.div>
            </div>
            <div className="space-y-1">
              <p className="text-gray-300 text-sm font-medium">
                Drag & drop or click
              </p>
              <p className="text-gray-500 text-xs">
                PNG, JPG, JPEG, HEIC
              </p>
            </div>
          </div>
        )}
      </motion.div>
    </Card>
  );
};

export default UploadCard;
