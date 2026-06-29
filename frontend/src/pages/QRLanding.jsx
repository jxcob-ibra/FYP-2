import React from 'react';
import { Link } from 'react-router-dom';
import { Shield, Lock, Unlock, ShieldCheck, LockKeyhole, Zap, QrCode } from 'lucide-react';
import { motion } from 'framer-motion';
import Button from '../components/common/Button';
import Card from '../components/common/Card';

const QRLanding = () => {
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
      icon: QrCode,
      title: 'Secure QR Codes',
      description: 'QR codes contain only secure URLs pointing to encrypted data stored on the server.',
      color: 'cyber-green'
    },
    {
      icon: Zap,
      title: 'Easy Scanning',
      description: 'Scan with any QR reader or upload QR images directly to the platform.',
      color: 'cyber-pink'
    }
  ];

  const stats = [
    { value: '256-bit', label: 'Encryption', icon: LockKeyhole },
    { value: 'Argon2id', label: 'KDF', icon: ShieldCheck },
    { value: 'URL-Only', label: 'QR Content', icon: QrCode },
    { value: 'Secure', label: 'Storage', icon: Shield },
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
          <span className="text-sm text-gray-300">Secure QR Code Messaging</span>
        </motion.div>

        <motion.h1
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.3 }}
          className="text-5xl md:text-6xl font-bold text-white mb-4"
        >
          Secure QR Codes
        </motion.h1>

        <motion.p
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.4 }}
          className="text-xl text-gray-400 max-w-2xl mx-auto mb-8"
        >
          Generate secure QR codes containing encrypted messages. Scan with any device or upload to decrypt.
        </motion.p>

        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.5 }}
          className="flex flex-col sm:flex-row gap-4 justify-center"
        >
          <Link to="/qr/embed">
            <Button className="w-full sm:w-auto" icon={Lock}>
              Generate QR
            </Button>
          </Link>
          <Link to="/qr/extract">
            <Button variant="secondary" className="w-full sm:w-auto" icon={Unlock}>
              Decrypt QR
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
            QR codes contain only secure URLs pointing to encrypted messages stored on the server. 
            The encrypted data is never embedded in the QR code itself. All encryption uses AES-256-GCM 
            with Argon2id key derivation.
          </p>
          <div className="flex flex-wrap justify-center gap-3">
            <div className="bg-slate-900/50 border border-slate-800/50 px-4 py-2 rounded-full text-sm text-gray-300">
              <ShieldCheck className="w-3 h-3 inline mr-2 text-cyber-green" />
              URL-Only QR Codes
            </div>
            <div className="bg-slate-900/50 border border-slate-800/50 px-4 py-2 rounded-full text-sm text-gray-300">
              <ShieldCheck className="w-3 h-3 inline mr-2 text-cyber-green" />
              Server-Side Storage
            </div>
            <div className="bg-slate-900/50 border border-slate-800/50 px-4 py-2 rounded-full text-sm text-gray-300">
              <ShieldCheck className="w-3 h-3 inline mr-2 text-cyber-green" />
              Platform Verification
            </div>
          </div>
        </Card>
      </motion.div>
    </div>
  );
};

export default QRLanding;
