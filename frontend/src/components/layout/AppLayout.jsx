import React from 'react';
import { Outlet } from 'react-router-dom';
import AppHeader from './AppHeader';
import AppFooter from './AppFooter';

/**
 * AppLayout - Unified layout wrapper for all pages
 * Provides consistent header, footer, and responsive layout across the entire application
 * Ensures visual consistency between Landing, Embed, Extract, and About pages
 */
const AppLayout = () => {
  return (
    <div className="min-h-screen bg-slate-950 flex flex-col">
      <AppHeader />
      <main className="flex-grow pt-20 pb-8 px-4 sm:px-6 lg:px-8">
        <Outlet />
      </main>
      <AppFooter />
    </div>
  );
};

export default AppLayout;
