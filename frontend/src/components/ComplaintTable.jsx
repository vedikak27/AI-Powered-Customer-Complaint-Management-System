import React from 'react';
import { Link } from 'react-router-dom';
import { format } from 'date-fns';
import { ChevronRight, Loader } from 'lucide-react';

const riskColors = {
  Critical: 'bg-red-100 text-red-800',
  High: 'bg-orange-100 text-orange-800',
  Medium: 'bg-yellow-100 text-yellow-800',
  Low: 'bg-green-100 text-green-800',
};

const statusColors = {
  Draft: 'bg-gray-100 text-gray-800',
  Submitted: 'bg-blue-100 text-blue-800',
  'Under Review': 'bg-indigo-100 text-indigo-800',
  'In Progress': 'bg-purple-100 text-purple-800',
  Resolved: 'bg-green-100 text-green-800',
  Closed: 'bg-gray-100 text-gray-800',
};

export default function ComplaintTable({ complaints, loading }) {
  if (loading) {
    return (
      <div className="flex items-center justify-center py-12">
        <Loader className="animate-spin text-blue-600" size={24} />
      </div>
    );
  }

  if (complaints.length === 0) {
    return (
      <div className="text-center py-12">
        <p className="text-gray-500">No complaints found</p>
      </div>
    );
  }

  return (
    <table className="w-full">
      <thead className="bg-gray-50 border-b border-gray-200">
        <tr>
          <th className="px-6 py-3 text-left text-xs font-medium text-gray-700 uppercase">ID</th>
          <th className="px-6 py-3 text-left text-xs font-medium text-gray-700 uppercase">Product</th>
          <th className="px-6 py-3 text-left text-xs font-medium text-gray-700 uppercase">Customer</th>
          <th className="px-6 py-3 text-left text-xs font-medium text-gray-700 uppercase">Type</th>
          <th className="px-6 py-3 text-left text-xs font-medium text-gray-700 uppercase">Risk</th>
          <th className="px-6 py-3 text-left text-xs font-medium text-gray-700 uppercase">Status</th>
          <th className="px-6 py-3 text-left text-xs font-medium text-gray-700 uppercase">Date</th>
          <th className="px-6 py-3 text-left text-xs font-medium text-gray-700 uppercase"></th>
        </tr>
      </thead>
      <tbody className="divide-y divide-gray-200">
        {complaints.map((complaint) => (
          <tr key={complaint.id} className="hover:bg-gray-50 transition-colors">
            <td className="px-6 py-4 text-sm text-gray-900">
              <span className="font-mono text-xs bg-gray-100 px-2 py-1 rounded">
                {complaint.complaint_id?.substring(0, 12)}...
              </span>
            </td>
            <td className="px-6 py-4 text-sm text-gray-900 font-medium">
              {complaint.product_name}
            </td>
            <td className="px-6 py-4 text-sm text-gray-600">
              {complaint.customer_name}
            </td>
            <td className="px-6 py-4 text-sm text-gray-600">
              {complaint.complaint_type}
            </td>
            <td className="px-6 py-4">
              <span className={`px-3 py-1 text-xs font-semibold rounded-full ${riskColors[complaint.risk_level] || riskColors.Low}`}>
                {complaint.risk_level || 'Not Assessed'}
              </span>
            </td>
            <td className="px-6 py-4">
              <span className={`px-3 py-1 text-xs font-semibold rounded-full ${statusColors[complaint.status] || statusColors.Draft}`}>
                {complaint.status}
              </span>
            </td>
            <td className="px-6 py-4 text-sm text-gray-600">
              {format(new Date(complaint.created_at), 'MMM dd, yyyy')}
            </td>
            <td className="px-6 py-4">
              <Link
                to={`/complaint/${complaint.id}`}
                className="text-blue-600 hover:text-blue-800 transition-colors"
              >
                <ChevronRight size={20} />
              </Link>
            </td>
          </tr>
        ))}
      </tbody>
    </table>
  );
}
