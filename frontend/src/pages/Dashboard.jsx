import React, { useEffect, useState } from 'react';
import { useDispatch, useSelector } from 'react-redux';
import { fetchComplaints } from '../redux/slices/complaintSlice';
import { Link } from 'react-router-dom';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, PieChart, Pie, Cell } from 'recharts';
import { AlertCircle, TrendingUp, Clock, CheckCircle } from 'lucide-react';
import StatCard from '../components/StatCard';
import ComplaintTable from '../components/ComplaintTable';

const COLORS = {
  Critical: '#dc2626',
  High: '#f59e0b',
  Medium: '#eab308',
  Low: '#10b981',
};

export default function Dashboard() {
  const dispatch = useDispatch();
  const { items: complaints, total, loading } = useSelector(state => state.complaints);
  const [stats, setStats] = useState({
    total: 0,
    critical: 0,
    pending: 0,
    resolved: 0,
  });

  useEffect(() => {
    dispatch(fetchComplaints({ skip: 0, limit: 50 }));
  }, [dispatch]);

  useEffect(() => {
    if (complaints.length > 0) {
      const criticalCount = complaints.filter(c => c.risk_level === 'Critical').length;
      const pendingCount = complaints.filter(c => c.status === 'Draft' || c.status === 'Under Review').length;
      const resolvedCount = complaints.filter(c => c.status === 'Resolved').length;

      setStats({
        total: complaints.length,
        critical: criticalCount,
        pending: pendingCount,
        resolved: resolvedCount,
      });
    }
  }, [complaints]);

  // Prepare data for charts
  const riskDistribution = [
    {
      name: 'Critical',
      value: complaints.filter(c => c.risk_level === 'Critical').length,
    },
    {
      name: 'High',
      value: complaints.filter(c => c.risk_level === 'High').length,
    },
    {
      name: 'Medium',
      value: complaints.filter(c => c.risk_level === 'Medium').length,
    },
    {
      name: 'Low',
      value: complaints.filter(c => c.risk_level === 'Low').length,
    },
  ];

  const statusDistribution = [
    {
      name: 'Draft',
      count: complaints.filter(c => c.status === 'Draft').length,
    },
    {
      name: 'Under Review',
      count: complaints.filter(c => c.status === 'Under Review').length,
    },
    {
      name: 'In Progress',
      count: complaints.filter(c => c.status === 'In Progress').length,
    },
    {
      name: 'Resolved',
      count: complaints.filter(c => c.status === 'Resolved').length,
    },
    {
      name: 'Closed',
      count: complaints.filter(c => c.status === 'Closed').length,
    },
  ];

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex justify-between items-center">
        <div>
          <h1 className="text-3xl font-bold text-gray-900">Complaint Dashboard</h1>
          <p className="text-gray-500 mt-1">Real-time monitoring and AI risk assessment</p>
        </div>
        <Link
          to="/new-complaint"
          className="bg-blue-600 text-white px-6 py-2 rounded-lg hover:bg-blue-700 transition-colors font-medium"
        >
          + New Complaint
        </Link>
      </div>

      {/* Stats Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        <StatCard
          icon={AlertCircle}
          title="Total Complaints"
          value={stats.total}
          trend="+12% this month"
          color="blue"
        />
        <StatCard
          icon={AlertCircle}
          title="Critical Issues"
          value={stats.critical}
          trend={`${((stats.critical / stats.total) * 100).toFixed(1)}% of total`}
          color="red"
        />
        <StatCard
          icon={Clock}
          title="Pending Review"
          value={stats.pending}
          trend="Requires attention"
          color="amber"
        />
        <StatCard
          icon={CheckCircle}
          title="Resolved"
          value={stats.resolved}
          trend={`${((stats.resolved / stats.total) * 100).toFixed(1)}% resolved`}
          color="green"
        />
      </div>

      {/* Charts */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Risk Distribution */}
        <div className="bg-white rounded-lg shadow p-6">
          <h3 className="text-lg font-semibold text-gray-900 mb-4">Risk Level Distribution</h3>
          <ResponsiveContainer width="100%" height={300}>
            <PieChart>
              <Pie
                data={riskDistribution}
                cx="50%"
                cy="50%"
                labelLine={false}
                label={({ name, value }) => `${name}: ${value}`}
                outerRadius={80}
                fill="#8884d8"
                dataKey="value"
              >
                {riskDistribution.map((entry, index) => (
                  <Cell key={`cell-${index}`} fill={COLORS[entry.name]} />
                ))}
              </Pie>
              <Tooltip />
            </PieChart>
          </ResponsiveContainer>
        </div>

        {/* Status Distribution */}
        <div className="bg-white rounded-lg shadow p-6">
          <h3 className="text-lg font-semibold text-gray-900 mb-4">Complaint Status</h3>
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={statusDistribution}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="name" angle={-45} textAnchor="end" height={80} />
              <YAxis />
              <Tooltip />
              <Bar dataKey="count" fill="#3b82f6" />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </div>

      {/* Recent Complaints Table */}
      <div className="bg-white rounded-lg shadow">
        <div className="p-6 border-b border-gray-200">
          <h3 className="text-lg font-semibold text-gray-900">Recent Complaints</h3>
        </div>
        <div className="overflow-x-auto">
          <ComplaintTable complaints={complaints.slice(0, 10)} loading={loading} />
        </div>
      </div>
    </div>
  );
}
