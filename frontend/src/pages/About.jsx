import React from 'react';
import { 
  Shield, Lock, Image as ImageIcon, 
  CheckCircle, ArrowRight, Layers, Cpu, Database, Code, 
  Server, ShieldCheck, Key, Eye, Download, Upload
} from 'lucide-react';
import { motion } from 'framer-motion';
import Card from '../components/common/Card';

const About = () => {
  const supportedMedia = [
    {
      category: 'Images',
      icon: ImageIcon,
      color: 'cyber-accent',
      formats: ['PNG', 'JPEG/JPG', 'HEIC (auto-converted to PNG)']
    }
  ];

  const stegoAlgorithms = [
    {
      media: 'Images',
      algorithm: 'Edge-Based LSB Steganography',
      description: 'Identifies edge pixels in images using Canny edge detection and embeds data in the least significant bits of these high-frequency areas. This makes the hidden data virtually undetectable to human vision and statistical analysis.',
      why: 'Edges naturally contain noise, making bit modifications imperceptible. This provides maximum capacity while maintaining visual quality.'
    }
  ];

  const techStack = {
    frontend: [
      { name: 'React', desc: 'Component-based UI framework' },
      { name: 'TypeScript', desc: 'Type-safe JavaScript' },
      { name: 'Tailwind CSS', desc: 'Utility-first CSS framework' },
      { name: 'Framer Motion', desc: 'Animation library' }
    ],
    backend: [
      { name: 'Python', desc: 'Core programming language' },
      { name: 'FastAPI', desc: 'High-performance web framework' },
      { name: 'Pydantic', desc: 'Data validation using Python type annotations' }
    ],
    cryptography: [
      { name: 'Argon2id', desc: 'Password-based key derivation' },
      { name: 'AES-256-GCM', desc: 'Authenticated encryption' },
      { name: 'cryptography', desc: 'Python cryptography library' }
    ],
    imageProcessing: [
      { name: 'OpenCV', desc: 'Computer vision and image processing' },
      { name: 'Pillow', desc: 'Python image processing library' },
      { name: 'NumPy', desc: 'Numerical computing' }
    ],
    architecture: [
      { name: 'REST API', desc: 'API architecture' },
      { name: 'Modular', desc: 'Component-based design' },
      { name: 'Service Layer', desc: 'Business logic separation' }
    ]
  };

  const securityFeatures = [
    { title: 'Password-Based Encryption', desc: 'Your password is the only key to decrypt messages' },
    { title: 'Authenticated Encryption', desc: 'AES-256-GCM ensures both confidentiality and integrity' },
    { title: 'Platform Verification', desc: 'Every file contains a signature to verify authenticity' },
    { title: 'Randomized Embedding', desc: 'Data positions are randomized based on encryption key' },
    { title: 'Media Validation', desc: 'File format validation prevents malicious uploads' },
    { title: 'File Integrity', desc: 'Checksums verify file integrity during processing' }
  ];

  return (
    <div className="max-w-7xl mx-auto space-y-12">
      {/* Header */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        className="mb-8"
      >
        <h1 className="text-3xl font-bold text-white mb-2">About SecureStego</h1>
        <p className="text-gray-400">
          A professional secure image steganography platform for hiding encrypted messages in digital images
        </p>
      </motion.div>

      {/* Project Overview */}
      <Card variant="default">
        <div className="flex items-start space-x-4 mb-6">
          <Shield className="w-8 h-8 text-cyber-accent mt-1" />
          <div>
            <h2 className="text-xl font-semibold text-white mb-3">Project Overview</h2>
            <p className="text-gray-400 text-sm leading-relaxed">
              SecureStego is a professional-grade image steganography platform that enables users to securely hide encrypted messages 
              within digital images. The system combines military-grade encryption with advanced steganography 
              techniques to provide a secure method for confidential communication.
            </p>
          </div>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mt-6">
          {[
            { icon: Upload, text: 'Upload image files (PNG, JPG, JPEG, HEIC)' },
            { icon: Lock, text: 'Encrypt messages with AES-256-GCM' },
            { icon: Layers, text: 'Hide encrypted data using edge-based LSB' },
            { icon: Eye, text: 'Extract messages with correct password only' }
          ].map((item, index) => (
            <div key={index} className="flex items-center space-x-3 bg-slate-900/50 rounded-lg p-3">
              <item.icon className="w-5 h-5 text-cyber-accent" />
              <span className="text-sm text-gray-300">{item.text}</span>
            </div>
          ))}
        </div>
      </Card>

      {/* Supported Media */}
      <div>
        <h2 className="text-xl font-semibold text-white mb-6">Supported Image Formats</h2>
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
          {supportedMedia.map((media, index) => (
            <motion.div
              key={media.category}
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: index * 0.1 }}
            >
              <Card variant="default" hover>
                <media.icon className={`w-8 h-8 text-${media.color} mb-3`} />
                <h3 className="text-lg font-semibold text-white mb-2">{media.category}</h3>
                <div className="flex flex-wrap gap-2">
                  {media.formats.map((format) => (
                    <span key={format} className="text-xs bg-slate-900/50 text-gray-400 px-2 py-1 rounded">
                      {format}
                    </span>
                  ))}
                </div>
              </Card>
            </motion.div>
          ))}
        </div>
      </div>

      {/* Steganography Algorithms */}
      <div>
        <h2 className="text-xl font-semibold text-white mb-6">Steganography Algorithms</h2>
        <div className="space-y-4">
          {stegoAlgorithms.map((algo, index) => (
            <motion.div
              key={algo.media}
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: index * 0.1 }}
            >
              <Card variant="default">
                <div className="flex items-start justify-between mb-4">
                  <div>
                    <h3 className="text-lg font-semibold text-white">{algo.media}</h3>
                    <p className={`text-sm text-${algo.color} font-medium`}>{algo.algorithm}</p>
                  </div>
                  <Layers className="w-6 h-6 text-gray-500" />
                </div>
                <p className="text-gray-400 text-sm mb-4">{algo.description}</p>
                <div className="bg-slate-900/50 rounded-lg p-3">
                  <p className="text-xs text-gray-500 mb-1">Why this algorithm?</p>
                  <p className="text-xs text-gray-400">{algo.why}</p>
                </div>
              </Card>
            </motion.div>
          ))}
        </div>
      </div>

      {/* Encryption */}
      <Card variant="bordered" className="bg-cyber-purple/5 border-cyber-purple/20">
        <div className="flex items-start space-x-4 mb-6">
          <Key className="w-8 h-8 text-cyber-purple mt-1" />
          <div>
            <h2 className="text-xl font-semibold text-white mb-3">Encryption Layer</h2>
            <p className="text-gray-400 text-sm">
              Before any steganography, messages are encrypted using industry-standard cryptographic algorithms.
            </p>
          </div>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          <div>
            <h3 className="text-lg font-semibold text-white mb-3 flex items-center space-x-2">
              <ShieldCheck className="w-5 h-5 text-cyber-accent" />
              <span>Argon2id Key Derivation</span>
            </h3>
            <p className="text-gray-400 text-sm mb-3">
              Password-Based Key Derivation Function that converts your password into a cryptographic key.
            </p>
            <ul className="space-y-2 text-xs text-gray-500">
              <li className="flex items-start space-x-2">
                <CheckCircle className="w-3 h-3 text-cyber-green mt-0.5 flex-shrink-0" />
                <span>Memory-hard to prevent GPU/ASIC attacks</span>
              </li>
              <li className="flex items-start space-x-2">
                <CheckCircle className="w-3 h-3 text-cyber-green mt-0.5 flex-shrink-0" />
                <span>Adaptive to hardware improvements</span>
              </li>
              <li className="flex items-start space-x-2">
                <CheckCircle className="w-3 h-3 text-cyber-green mt-0.5 flex-shrink-0" />
                <span>Industry-standard for password hashing</span>
              </li>
            </ul>
          </div>
          <div>
            <h3 className="text-lg font-semibold text-white mb-3 flex items-center space-x-2">
              <Lock className="w-5 h-5 text-cyber-accent" />
              <span>AES-256-GCM Encryption</span>
            </h3>
            <p className="text-gray-400 text-sm mb-3">
              Authenticated encryption with 256-bit keys for maximum security.
            </p>
            <ul className="space-y-2 text-xs text-gray-500">
              <li className="flex items-start space-x-2">
                <CheckCircle className="w-3 h-3 text-cyber-green mt-0.5 flex-shrink-0" />
                <span>256-bit key length (government-approved)</span>
              </li>
              <li className="flex items-start space-x-2">
                <CheckCircle className="w-3 h-3 text-cyber-green mt-0.5 flex-shrink-0" />
                <span>GCM mode provides authentication</span>
              </li>
              <li className="flex items-start space-x-2">
                <CheckCircle className="w-3 h-3 text-cyber-green mt-0.5 flex-shrink-0" />
                <span>Virtually impossible to crack without password</span>
              </li>
            </ul>
          </div>
        </div>
      </Card>

      {/* Platform Verification */}
      <Card variant="default">
        <div className="flex items-start space-x-4 mb-4">
          <ShieldCheck className="w-8 h-8 text-cyber-green mt-1" />
          <div>
            <h2 className="text-xl font-semibold text-white mb-3">Platform Verification</h2>
            <p className="text-gray-400 text-sm">
              Every file generated by SecureStego contains an internal platform signature. During extraction, 
              the system verifies this signature to ensure the file was created by our platform.
            </p>
          </div>
        </div>
        <div className="bg-slate-900/50 rounded-lg p-4">
          <div className="flex items-start space-x-3">
            <CheckCircle className="w-5 h-5 text-cyber-green mt-0.5 flex-shrink-0" />
            <p className="text-xs text-gray-400">
              Files created by external software will be rejected during extraction, ensuring only legitimate 
              SecureStego files can be processed. This prevents tampering and ensures data integrity.
            </p>
          </div>
        </div>
      </Card>

      {/* Technology Stack */}
      <div>
        <h2 className="text-xl font-semibold text-white mb-6">Technology Stack</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {Object.entries(techStack).map(([category, technologies], catIndex) => (
            <motion.div
              key={category}
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: catIndex * 0.1 }}
            >
              <Card variant="default">
                <div className="flex items-center space-x-2 mb-4">
                  {category === 'frontend' && <Code className="w-5 h-5 text-cyber-accent" />}
                  {category === 'backend' && <Server className="w-5 h-5 text-cyber-purple" />}
                  {category === 'cryptography' && <Lock className="w-5 h-5 text-cyber-pink" />}
                  {category === 'imageProcessing' && <Cpu className="w-5 h-5 text-cyber-green" />}
                  {category === 'architecture' && <Database className="w-5 h-5 text-cyber-purple" />}
                  <h3 className="text-sm font-semibold text-white capitalize">{category.replace(/([A-Z])/g, ' $1')}</h3>
                </div>
                <ul className="space-y-2">
                  {technologies.map((tech) => (
                    <li key={tech.name} className="text-xs">
                      <span className="text-gray-300 font-medium">{tech.name}</span>
                      <span className="text-gray-500 ml-1">- {tech.desc}</span>
                    </li>
                  ))}
                </ul>
              </Card>
            </motion.div>
          ))}
        </div>
      </div>

      {/* Security Features */}
      <div>
        <h2 className="text-xl font-semibold text-white mb-6">Security Features</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {securityFeatures.map((feature, index) => (
            <motion.div
              key={feature.title}
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: index * 0.1 }}
            >
              <Card variant="default" hover>
                <ShieldCheck className="w-6 h-6 text-cyber-green mb-3" />
                <h3 className="text-sm font-semibold text-white mb-2">{feature.title}</h3>
                <p className="text-xs text-gray-400">{feature.desc}</p>
              </Card>
            </motion.div>
          ))}
        </div>
      </div>

      {/* System Workflow - Embedding */}
      <div>
        <h2 className="text-xl font-semibold text-white mb-6">Embedding Workflow</h2>
        <Card variant="default">
          <div className="flex flex-col md:flex-row items-center justify-between space-y-4 md:space-y-0 md:space-x-4">
            {[
              { step: 'Upload Image', icon: Upload },
              { step: 'Enter Password', icon: Key },
              { step: 'Encrypt Message', icon: Lock },
              { step: 'Hide Payload', icon: Layers },
              { step: 'Download Stego PNG', icon: Download }
            ].map((item, index) => (
              <React.Fragment key={item.step}>
                <div className="flex flex-col items-center text-center">
                  <div className="w-12 h-12 rounded-full bg-cyber-accent/10 flex items-center justify-center mb-2">
                    <item.icon className="w-6 h-6 text-cyber-accent" />
                  </div>
                  <span className="text-xs text-gray-300">{item.step}</span>
                </div>
                {index < 4 && <ArrowRight className="w-6 h-6 text-gray-600 rotate-90 md:rotate-0 hidden md:block" />}
              </React.Fragment>
            ))}
          </div>
        </Card>
      </div>

      {/* System Workflow - Extraction */}
      <div>
        <h2 className="text-xl font-semibold text-white mb-6">Extraction Workflow</h2>
        <Card variant="default">
          <div className="flex flex-col md:flex-row items-center justify-between space-y-4 md:space-y-0 md:space-x-4">
            {[
              { step: 'Upload Stego PNG', icon: Upload },
              { step: 'Enter Password', icon: Key },
              { step: 'Verify Signature', icon: ShieldCheck },
              { step: 'Extract Payload', icon: Layers },
              { step: 'Decrypt Message', icon: Lock },
              { step: 'Display Message', icon: Eye }
            ].map((item, index) => (
              <React.Fragment key={item.step}>
                <div className="flex flex-col items-center text-center">
                  <div className="w-12 h-12 rounded-full bg-cyber-purple/10 flex items-center justify-center mb-2">
                    <item.icon className="w-6 h-6 text-cyber-purple" />
                  </div>
                  <span className="text-xs text-gray-300">{item.step}</span>
                </div>
                {index < 5 && <ArrowRight className="w-6 h-6 text-gray-600 rotate-90 md:rotate-0 hidden md:block" />}
              </React.Fragment>
            ))}
          </div>
        </Card>
      </div>

      {/* Privacy Notice */}
      <Card variant="bordered" className="bg-cyber-green/5 border-cyber-green/20 text-center py-8">
        <Shield className="w-12 h-12 text-cyber-green mx-auto mb-4" />
        <h2 className="text-xl font-bold text-white mb-2">
          Your Privacy Matters
        </h2>
        <p className="text-gray-400 max-w-2xl mx-auto mb-6 text-sm">
          SecureStego processes all data locally in your browser. No files or messages are ever sent to any server. 
          Your secrets stay with you - always.
        </p>
        <div className="flex flex-wrap justify-center gap-3">
          <div className="bg-slate-900/50 border border-slate-800/50 px-4 py-2 rounded-full text-xs text-gray-300">
            <CheckCircle className="w-3 h-3 inline mr-2 text-cyber-green" />
            No Server Storage
          </div>
          <div className="bg-slate-900/50 border border-slate-800/50 px-4 py-2 rounded-full text-xs text-gray-300">
            <CheckCircle className="w-3 h-3 inline mr-2 text-cyber-green" />
            Local Processing
          </div>
          <div className="bg-slate-900/50 border border-slate-800/50 px-4 py-2 rounded-full text-xs text-gray-300">
            <CheckCircle className="w-3 h-3 inline mr-2 text-cyber-green" />
            Zero Data Collection
          </div>
        </div>
      </Card>
    </div>
  );
};

export default About;
