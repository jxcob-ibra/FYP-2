import React from 'react';
import { Link } from 'react-router-dom';
import { Shield, Lock, Unlock, ShieldCheck, LockKeyhole, Layers, Zap, Image as ImageIcon } from 'lucide-react';
import { motion } from 'framer-motion';
import Button from '../components/common/Button';
import Card from '../components/common/Card';

const Landing = () => {
  const features = [
    {
      icon: LockKeyhole,
      title: 'AES-256-GCM Encryption',
      description: 'Military-grade encryption with authenticated encryption mode ensures message confidentiality and integrity.',
      color: 'cyber-accent'
    },
    {
      icon: ShieldCheck,
      title: 'Argon2id Key Derivation',
      description: 'Memory-hard key derivation function protects against brute-force and dictionary attacks.',
      color: 'cyber-purple'
    },
    {
      icon: Layers,
      title: 'Edge-Based LSB Steganography',
      description: 'Advanced steganography technique that hides data in image edges for maximum undetectability.',
      color: 'cyber-green'
    },
    {
      icon: Zap,
      title: 'Fast Processing',
      description: 'Optimized algorithms ensure quick encryption and embedding without compromising security.',
      color: 'cyber-pink'
    }
  ];

  const stats = [
    { value: '256-bit', label: 'Encryption', icon: LockKeyhole },
    { value: 'Argon2id', label: 'KDF', icon: ShieldCheck },
    { value: 'Edge-LSB', label: 'Steganography', icon: Layers },
    { value: '100%', label: 'Client-Side', icon: Shield },
  ];

  const supportedFormats = [
    { type: 'PNG', description: 'Lossless format, ideal for steganography' },
    { type: 'JPG/JPEG', description: 'Auto-converted to PNG for processing' },
    { type: 'HEIC', description: 'Auto-converted to PNG for processing' },
  ];

  return (
    <div className="max-w-7xl mx-auto">
      {/* Hero Section */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        className="text-center mb-16 pt-8"
      >
        <motion.div
          initial={{ opacity: 0, scale: 0.9 }}
          animate={{ opacity: 1, scale: 1 }}
          transition={{ delay: 0.2 }}
          className="inline-flex items-center space-x-2 bg-slate-900/50 border border-slate-800/50 px-4 py-2 rounded-full mb-6"
        >
          <ShieldCheck className="w-4 h-4 text-cyber-green" />
          <span className="text-sm text-gray-300">Military-Grade Security</span>
        </motion.div>

        <motion.h1
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.3 }}
          className="text-5xl md:text-6xl font-bold text-white mb-4"
        >
          Secure Image Steganography
        </motion.h1>

        <motion.p
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.4 }}
          className="text-xl text-gray-400 max-w-2xl mx-auto mb-8"
        >
          Hide encrypted messages inside images with professional-grade steganography using edge-based LSB technology.
        </motion.p>

        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.5 }}
          className="flex flex-col sm:flex-row gap-4 justify-center"
        >
          <Link to="/embed">
            <Button className="w-full sm:w-auto" icon={Lock}>
              Embed Image
            </Button>
          </Link>
          <Link to="/extract">
            <Button variant="secondary" className="w-full sm:w-auto" icon={Unlock}>
              Extract Image
            </Button>
          </Link>
        </motion.div>

        {/* Stats */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.6 }}
          className="grid grid-cols-2 md:grid-cols-4 gap-6 mt-12"
        >
          {stats.map((stat, index) => (
            <motion.div
              key={stat.label}
              initial={{ opacity: 0, scale: 0.9 }}
              animate={{ opacity: 1, scale: 1 }}
              transition={{ delay: 0.7 + index * 0.1 }}
              className="text-center"
            >
              <stat.icon className="w-6 h-6 text-cyber-accent mx-auto mb-2" />
              <div className="text-2xl font-bold text-white">{stat.value}</div>
              <div className="text-sm text-gray-500">{stat.label}</div>
            </motion.div>
          ))}
        </motion.div>
      </motion.div>

      {/* Supported Formats */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ delay: 0.8 }}
        className="mb-16"
      >
        <Card variant="default">
          <h2 className="text-2xl font-semibold text-white mb-6 text-center">Supported Image Formats</h2>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            {supportedFormats.map((format, index) => (
              <motion.div
                key={format.type}
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: 0.9 + index * 0.1 }}
                className="bg-slate-900/50 rounded-xl p-6 border border-slate-800/50 text-center"
              >
                <ImageIcon className="w-8 h-8 text-cyber-accent mx-auto mb-3" />
                <div className="text-white font-bold text-lg mb-1">{format.type}</div>
                <div className="text-xs text-gray-500">{format.description}</div>
              </motion.div>
            ))}
          </div>
        </Card>
      </motion.div>

      {/* Features Section */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ delay: 1.0 }}
        className="mb-16"
      >
        <h2 className="text-2xl font-semibold text-white mb-6 text-center">Security Features</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
          {features.map((feature, index) => (
            <motion.div
              key={feature.title}
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 1.1 + index * 0.1 }}
            >
              <Card variant="default" hover>
                <feature.icon className={`w-8 h-8 text-${feature.color} mb-4`} />
                <h3 className="text-lg font-semibold text-white mb-2">{feature.title}</h3>
                <p className="text-gray-400 text-sm">{feature.description}</p>
              </Card>
            </motion.div>
          ))}
        </div>
      </motion.div>

      {/* Security Highlights */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ delay: 1.5 }}
      >
        <Card variant="bordered" className="bg-cyber-green/5 border-cyber-green/20 text-center py-8">
          <ShieldCheck className="w-12 h-12 text-cyber-green mx-auto mb-4" />
          <h2 className="text-2xl font-bold text-white mb-3">
            Your Privacy Matters
          </h2>
          <p className="text-gray-400 max-w-2xl mx-auto mb-6">
            All messages are encrypted using AES-256-GCM with Argon2id key derivation before being embedded 
            using edge-based LSB steganography. Your password is never stored or transmitted in plaintext.
          </p>
          <div className="flex flex-wrap justify-center gap-3">
            <div className="bg-slate-900/50 border border-slate-800/50 px-4 py-2 rounded-full text-sm text-gray-300">
              <ShieldCheck className="w-3 h-3 inline mr-2 text-cyber-green" />
              No Server Storage
            </div>
            <div className="bg-slate-900/50 border border-slate-800/50 px-4 py-2 rounded-full text-sm text-gray-300">
              <ShieldCheck className="w-3 h-3 inline mr-2 text-cyber-green" />
              Local Processing
            </div>
            <div className="bg-slate-900/50 border border-slate-800/50 px-4 py-2 rounded-full text-sm text-gray-300">
              <ShieldCheck className="w-3 h-3 inline mr-2 text-cyber-green" />
              Zero Data Collection
            </div>
          </div>
        </Card>
      </motion.div>
    </div>
  );
};

export default Landing;
