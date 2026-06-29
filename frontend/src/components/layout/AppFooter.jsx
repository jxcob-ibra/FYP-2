import React from 'react';
import { Shield, Lock, ShieldCheck } from 'lucide-react';

/**
 * AppFooter - Unified footer for all pages
 * Displays system status and security information
 * Used across Landing, Embed, Extract, and About pages
 */
const AppFooter = () => {
  return (
    <footer className="border-t border-slate-800/50 bg-slate-950/50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
        <div className="flex flex-col md:flex-row justify-between items-center space-y-4 md:space-y-0">
          {/* Brand */}
          <div className="flex items-center space-x-2">
            <Shield className="w-5 h-5 text-cyber-accent" />
            <span className="text-sm text-gray-400">SecureStego v1.0</span>
          </div>

          {/* Security Indicators */}
          <div className="flex items-center space-x-6">
            <div className="flex items-center space-x-2 text-xs text-gray-500">
              <Lock className="w-4 h-4 text-cyber-green" />
              <span>AES-256 Encryption</span>
            </div>
            <div className="flex items-center space-x-2 text-xs text-gray-500">
              <ShieldCheck className="w-4 h-4 text-cyber-accent" />
              <span>Argon2id KDF</span>
            </div>
            <div className="flex items-center space-x-2 text-xs text-gray-500">
              <Shield className="w-4 h-4 text-cyber-purple" />
              <span>LSB Steganography</span>
            </div>
          </div>

          {/* Copyright */}
          <div className="text-xs text-gray-600">
            © 2024 SecureStego. All rights reserved.
          </div>
        </div>
      </div>
    </footer>
  );
};

export default AppFooter;
