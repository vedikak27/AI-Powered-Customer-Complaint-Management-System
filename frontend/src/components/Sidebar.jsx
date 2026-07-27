import React from 'react';
import { Link, useLocation } from 'react-router-dom';
import { FileText, Plus, Settings, BarChart3, AlertCircle } from 'lucide-react';

export default function Sidebar({ isOpen }) {
  const location = useLocation();

  const menuItems = [
    { icon: BarChart3, label: 'Dashboard', path: '/', id: 'dashboard' },
    { icon: Plus, label: 'New Complaint', path: '/new-complaint', id: 'new' },
    { icon: FileText, label: 'All Complaints', path: '/', id: 'complaints' },
    { icon: AlertCircle, label: 'High Risk', path: '/?filter=high', id: 'high-risk' },
    { icon: Settings, label: 'Settings', path: '/settings', id: 'settings' },
  ];

  const isActive = (path) => {
    return location.pathname === path || 
           (path === '/' && location.pathname === '/');
  };

  return (
    <aside
      className={`${
        isOpen ? 'w-64' : 'w-0'
      } bg-gradient-to-b from-slate-900 to-slate-800 text-white transition-all duration-300 overflow-hidden flex flex-col shadow-lg`}
    >
      {/* Logo */}
      <div className="p-6 border-b border-slate-700">
        <div className="flex items-center gap-2">
          <div className="w-8 h-8 bg-blue-500 rounded-lg flex items-center justify-center">
            <AlertCircle size={20} />
          </div>
          <div>
            <h1 className="font-bold text-lg">CompliAI</h1>
            <p className="text-xs text-slate-400">Complaint System</p>
          </div>
        </div>
      </div>

      {/* Navigation */}
      <nav className="flex-1 px-4 py-6">
        <div className="space-y-2">
          {menuItems.map((item) => {
            const Icon = item.icon;
            const active = isActive(item.path);
            return (
              <Link
                key={item.id}
                to={item.path}
                className={`flex items-center gap-3 px-4 py-3 rounded-lg transition-colors ${
                  active
                    ? 'bg-blue-600 text-white'
                    : 'text-slate-300 hover:bg-slate-700 hover:text-white'
                }`}
              >
                <Icon size={20} />
                <span className="text-sm font-medium">{item.label}</span>
              </Link>
            );
          })}
        </div>
      </nav>

      {/* Footer */}
      <div className="p-4 border-t border-slate-700">
        <div className="bg-slate-700 bg-opacity-50 rounded-lg p-4">
          <p className="text-xs text-slate-300">
            <span className="font-semibold">Pharmaceutical</span> Complaint Management
          </p>
          <p className="text-xs text-slate-400 mt-1">Powered by AI</p>
        </div>
      </div>
    </aside>
  );
}
