import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import ErrorBoundary from './components/common/ErrorBoundary';
import AppHeader from './components/layout/AppHeader';
import AppFooter from './components/layout/AppFooter';
import Landing from './pages/Landing';
import EmbedMessage from './pages/EmbedMessage';
import ExtractMessage from './pages/ExtractMessage';
import QRLanding from './pages/QRLanding';
import QREmbed from './pages/QREmbed';
import QRExtract from './pages/QRExtract';
import QRAccess from './pages/QRAccess';
import About from './pages/About';
import NotFound from './pages/NotFound';

function App() {
  return (
    <ErrorBoundary>
      <Router>
        <div className="min-h-screen bg-slate-950 text-white flex flex-col">
          <AppHeader />
          <main className="flex-grow pt-20 pb-8 px-4 sm:px-6 lg:px-8">
            <Routes>
              <Route path="/" element={<Landing />} />
              <Route path="/embed" element={<EmbedMessage />} />
              <Route path="/extract" element={<ExtractMessage />} />
              <Route path="/qr" element={<QRLanding />} />
              <Route path="/qr/embed" element={<QREmbed />} />
              <Route path="/qr/extract" element={<QRExtract />} />
              <Route path="/qr/:messageId" element={<QRAccess />} />
              <Route path="/about" element={<About />} />
              <Route path="*" element={<NotFound />} />
            </Routes>
          </main>
          <AppFooter />
        </div>
      </Router>
    </ErrorBoundary>
  );
}

export default App;
