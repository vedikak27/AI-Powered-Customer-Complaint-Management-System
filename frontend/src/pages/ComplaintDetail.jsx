import React, { useEffect, useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { useDispatch, useSelector } from 'react-redux';
import { fetchComplaintById, updateComplaint } from '../redux/slices/complaintSlice';
import { runRiskAssessment } from '../redux/slices/assessmentSlice';
import { showNotification } from '../redux/slices/uiSlice';
import RiskAssessmentPanel from '../components/RiskAssessmentPanel';
import { ArrowLeft, Edit2, Save, X, Loader } from 'lucide-react';
import { format } from 'date-fns';

export default function ComplaintDetail() {
  const { id } = useParams();
  const navigate = useNavigate();
  const dispatch = useDispatch();
  const { currentComplaint: complaint, loading } = useSelector(state => state.complaints);
  const { assessment } = useSelector(state => state.assessment);
  const [isEditing, setIsEditing] = useState(false);
  const [formData, setFormData] = useState({});

  useEffect(() => {
    dispatch(fetchComplaintById(id));
  }, [dispatch, id]);

  useEffect(() => {
    if (complaint) {
      setFormData({
        status: complaint.status,
        assigned_to: complaint.assigned_to || '',
        findings: complaint.findings || '',
      });
      // Load assessment if exists
      if (!assessment && complaint.risk_level) {
        dispatch(runRiskAssessment(complaint.complaint_id));
      }
    }
  }, [complaint, dispatch, assessment]);

  const handleSave = async () => {
    try {
      await dispatch(updateComplaint({ complaintId: complaint.complaint_id, data: formData })).unwrap();
      dispatch(showNotification({
        type: 'success',
        message: 'Complaint updated successfully',
      }));
      setIsEditing(false);
    } catch (error) {
      dispatch(showNotification({
        type: 'error',
        message: 'Failed to update complaint',
      }));
    }
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center min-h-96">
        <Loader className="animate-spin text-blue-600" size={32} />
      </div>
    );
  }

  if (!complaint) {
    return (
      <div className="text-center py-12">
        <p className="text-gray-500 mb-4">Complaint not found</p>
        <button
          onClick={() => navigate('/')}
          className="bg-blue-600 text-white px-6 py-2 rounded-lg hover:bg-blue-700 transition-colors"
        >
          Back to Dashboard
        </button>
      </div>
    );
  }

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

  return (
    <div className="max-w-6xl mx-auto">
      {/* Header */}
      <div className="flex items-center justify-between mb-6">
        <button
          onClick={() => navigate('/')}
          className="flex items-center gap-2 text-blue-600 hover:text-blue-800 transition-colors"
        >
          <ArrowLeft size={20} />
          Back
        </button>
        <button
          onClick={() => isEditing ? handleSave() : setIsEditing(true)}
          className={`flex items-center gap-2 px-6 py-2 rounded-lg transition-colors font-medium ${
            isEditing
              ? 'bg-green-600 text-white hover:bg-green-700'
              : 'bg-blue-600 text-white hover:bg-blue-700'
          }`}
        >
          {isEditing ? (
            <>
              <Save size={20} />
              Save Changes
            </>
          ) : (
            <>
              <Edit2 size={20} />
              Edit
            </>
          )}
        </button>
      </div>

      {/* Main Content */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Left Column: Complaint Details */}
        <div className="lg:col-span-2 space-y-6">
          {/* Complaint Information Card */}
          <div className="bg-white rounded-lg shadow">
            <div className="px-6 py-4 border-b border-gray-200 flex items-center justify-between">
              <h2 className="text-xl font-semibold text-gray-900">Complaint Information</h2>
              <div className="flex gap-2">
                <span className={`px-3 py-1 text-xs font-semibold rounded-full ${riskColors[complaint.risk_level] || riskColors.Low}`}>
                  {complaint.risk_level || 'Not Assessed'}
                </span>
                <span className={`px-3 py-1 text-xs font-semibold rounded-full ${statusColors[complaint.status] || statusColors.Draft}`}>
                  {complaint.status}
                </span>
              </div>
            </div>

            <div className="p-6 space-y-6">
              {/* Complaint ID & Type */}
              <div className="grid grid-cols-2 gap-6">
                <div>
                  <p className="text-sm text-gray-600 mb-1">Complaint ID</p>
                  <p className="font-mono text-sm bg-gray-100 px-3 py-2 rounded">{complaint.complaint_id}</p>
                </div>
                <div>
                  <p className="text-sm text-gray-600 mb-1">Complaint Type</p>
                  <p className="font-medium text-gray-900">{complaint.complaint_type}</p>
                </div>
              </div>

              {/* Product Information */}
              <div className="border-t pt-6">
                <h3 className="font-semibold text-gray-900 mb-4">Product Information</h3>
                <div className="grid grid-cols-2 gap-6">
                  <div>
                    <p className="text-sm text-gray-600 mb-1">Product Name</p>
                    <p className="font-medium text-gray-900">{complaint.product_name}</p>
                  </div>
                  <div>
                    <p className="text-sm text-gray-600 mb-1">Batch/Lot Number</p>
                    <p className="font-medium text-gray-900">{complaint.batch_lot_number || 'N/A'}</p>
                  </div>
                  <div>
                    <p className="text-sm text-gray-600 mb-1">Product Code</p>
                    <p className="font-medium text-gray-900">{complaint.product_code || 'N/A'}</p>
                  </div>
                  <div>
                    <p className="text-sm text-gray-600 mb-1">Date Reported</p>
                    <p className="font-medium text-gray-900">{format(new Date(complaint.date_reported), 'MMM dd, yyyy')}</p>
                  </div>
                </div>
              </div>

              {/* Customer Information */}
              <div className="border-t pt-6">
                <h3 className="font-semibold text-gray-900 mb-4">Customer Information</h3>
                <div className="grid grid-cols-2 gap-6">
                  <div>
                    <p className="text-sm text-gray-600 mb-1">Name</p>
                    <p className="font-medium text-gray-900">{complaint.customer_name}</p>
                  </div>
                  <div>
                    <p className="text-sm text-gray-600 mb-1">Email</p>
                    <p className="font-medium text-gray-900">{complaint.customer_email || 'N/A'}</p>
                  </div>
                  <div>
                    <p className="text-sm text-gray-600 mb-1">Phone</p>
                    <p className="font-medium text-gray-900">{complaint.customer_phone || 'N/A'}</p>
                  </div>
                  <div>
                    <p className="text-sm text-gray-600 mb-1">Location</p>
                    <p className="font-medium text-gray-900">{complaint.customer_location || 'N/A'}</p>
                  </div>
                </div>
              </div>

              {/* Complaint Description */}
              <div className="border-t pt-6">
                <h3 className="font-semibold text-gray-900 mb-4">Complaint Description</h3>
                <div className="space-y-4">
                  <div>
                    <p className="text-sm text-gray-600 mb-2">Summary</p>
                    <p className="text-gray-900 bg-gray-50 p-3 rounded">{complaint.description}</p>
                  </div>
                  {complaint.detailed_description && (
                    <div>
                      <p className="text-sm text-gray-600 mb-2">Details</p>
                      <p className="text-gray-900 bg-gray-50 p-3 rounded max-h-40 overflow-y-auto">
                        {complaint.detailed_description}
                      </p>
                    </div>
                  )}
                  {complaint.issue_location && (
                    <div>
                      <p className="text-sm text-gray-600 mb-2">Issue Location</p>
                      <p className="text-gray-900 bg-gray-50 p-3 rounded">{complaint.issue_location}</p>
                    </div>
                  )}
                </div>
              </div>
            </div>
          </div>

          {/* Editable Fields */}
          {isEditing && (
            <div className="bg-white rounded-lg shadow p-6">
              <h3 className="font-semibold text-gray-900 mb-4">Update Complaint</h3>
              <div className="space-y-4">
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">Status</label>
                  <select
                    value={formData.status}
                    onChange={(e) => setFormData({ ...formData, status: e.target.value })}
                    className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                  >
                    <option value="Draft">Draft</option>
                    <option value="Submitted">Submitted</option>
                    <option value="Under Review">Under Review</option>
                    <option value="In Progress">In Progress</option>
                    <option value="Resolved">Resolved</option>
                    <option value="Closed">Closed</option>
                  </select>
                </div>

                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">Assigned To</label>
                  <input
                    type="text"
                    value={formData.assigned_to}
                    onChange={(e) => setFormData({ ...formData, assigned_to: e.target.value })}
                    placeholder="QA Team Member Name"
                    className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                  />
                </div>

                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">Investigation Findings</label>
                  <textarea
                    value={formData.findings}
                    onChange={(e) => setFormData({ ...formData, findings: e.target.value })}
                    rows={4}
                    placeholder="Enter investigation findings and conclusions"
                    className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                  />
                </div>
              </div>
            </div>
          )}
        </div>

        {/* Right Column: Risk Assessment */}
        <div className="lg:col-span-1">
          {complaint.complaint_id && (
            <RiskAssessmentPanel complaintId={complaint.complaint_id} />
          )}
        </div>
      </div>
    </div>
  );
}
