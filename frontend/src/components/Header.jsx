import React from 'react';
import { Menu, Bell, User, Search } from 'lucide-react';

export default function Header({ onMenuClick }) {
  return (
    <header className="bg-white border-b border-gray-200 px-6 py-4 flex items-center justify-between">
      <div className="flex items-center gap-4 flex-1">
        <button
          onClick={onMenuClick}
          className="p-2 hover:bg-gray-100 rounded-lg transition-colors"
        >
          <Menu size={24} className="text-gray-700" />
        </button>

        <div className="hidden md:flex flex-1 max-w-md">
          <div className="flex items-center gap-2 bg-gray-100 rounded-lg px-4 py-2 w-full">
            <Search size={18} className="text-gray-400" />
            <input
              type="text"
              placeholder="Search complaints..."
              className="bg-transparent outline-none text-sm flex-1"
            />
          </div>
        </div>
      </div>

      <div className="flex items-center gap-6">
        <button className="p-2 hover:bg-gray-100 rounded-lg transition-colors relative">
          <Bell size={20} className="text-gray-700" />
          <span className="absolute top-1 right-1 w-2 h-2 bg-red-500 rounded-full"></span>
        </button>

        <button className="flex items-center gap-2 hover:bg-gray-100 px-3 py-2 rounded-lg transition-colors">
          <div className="w-8 h-8 bg-gradient-to-br from-blue-500 to-blue-600 rounded-full flex items-center justify-center">
            <User size={16} className="text-white" />
          </div>
          <span className="text-sm font-medium text-gray-700">QA Team</span>
        </button>
      </div>
    </header>
  );
}
