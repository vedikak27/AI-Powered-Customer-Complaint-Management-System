import React from 'react';
import { Upload, File } from 'lucide-react';

export default function PDFUpload({ onUpload, loading }) {
  const handleDrop = (e) => {
    e.preventDefault();
    const files = e.dataTransfer.files;
    if (files.length > 0) {
      const file = files[0];
      if (file.type === 'application/pdf') {
        onUpload(file);
      } else {
        alert('Please upload a PDF file');
      }
    }
  };

  const handleChange = (e) => {
    const files = e.target.files;
    if (files.length > 0) {
      const file = files[0];
      if (file.type === 'application/pdf') {
        onUpload(file);
      } else {
        alert('Please upload a PDF file');
      }
    }
  };

  return (
    <div className="bg-white rounded-lg shadow p-8">
      <div
        onDrop={handleDrop}
        onDragOver={(e) => e.preventDefault()}
        className="border-2 border-dashed border-gray-300 rounded-lg p-12 text-center hover:border-blue-500 hover:bg-blue-50 transition-colors cursor-pointer"
      >
        <input
          type="file"
          accept=".pdf"
          onChange={handleChange}
          disabled={loading}
          className="hidden"
          id="pdf-upload"
        />
        <label htmlFor="pdf-upload" className="cursor-pointer">
          <Upload size={48} className="mx-auto text-gray-400 mb-4" />
          <h3 className="text-lg font-semibold text-gray-900 mb-1">
            Upload Complaint Document
          </h3>
          <p className="text-gray-500 mb-4">
            Drag and drop your PDF or click to select
          </p>
          <button
            type="button"
            disabled={loading}
            className="bg-blue-600 text-white px-6 py-2 rounded-lg hover:bg-blue-700 transition-colors disabled:opacity-50"
          >
            {loading ? 'Processing...' : 'Select PDF'}
          </button>
        </label>
      </div>

      <div className="mt-8 bg-blue-50 border border-blue-200 rounded-lg p-4">
        <h4 className="font-semibold text-blue-900 mb-2 flex items-center gap-2">
          <File size={18} />
          Supported Formats
        </h4>
        <ul className="text-sm text-blue-800 space-y-1">
          <li>PDF documents with complaint details</li>
          <li>Automatically extracts: Product name, batch number, customer info, description</li>
          <li>Supports scanned documents with text layer</li>
        </ul>
      </div>
    </div>
  );
}
