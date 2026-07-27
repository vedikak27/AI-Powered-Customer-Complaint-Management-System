import React, { useState } from 'react';
import { useDispatch } from 'react-redux';
import { useNavigate } from 'react-router-dom';
import { createComplaint, uploadPDF } from '../redux/slices/complaintSlice';
import { showNotification } from '../redux/slices/uiSlice';
import PDFUpload from '../components/PDFUpload';
import RiskAssessmentPanel from '../components/RiskAssessmentPanel';
import { FileText, Form as FormIcon } from 'lucide-react';

export default function ComplaintForm() {
  const dispatch = useDispatch();
  const navigate = useNavigate();
  const [formTab, setFormTab] = useState('form'); // 'form' or 'pdf'
  const [formData, setFormData] = useState({
    complaint_type: '',
    product_name: '',
    batch_lot_number: '',
    product_code: '',
    customer_name: '',
    customer_email: '',
    customer_phone: '',
    customer_location: '',
    description: '',
    detailed_description: '',
    issue_location: '',
  });

  const [loading, setLoading] = useState(false);
  const [currentComplaintId, setCurrentComplaintId] = useState(null);

  const handleInputChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: value,
    }));
  };

  const handleFormSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);

    try {
      const result = await dispatch(createComplaint(formData)).unwrap();
      dispatch(showNotification({
        type: 'success',
        message: 'Complaint created successfully',
      }));
      setCurrentComplaintId(result.complaint_id);
      
      // Reset form
      setFormData({
        complaint_type: '',
        product_name: '',
        batch_lot_number: '',
        product_code: '',
        customer_name: '',
        customer_email: '',
        customer_phone: '',
        customer_location: '',
        description: '',
        detailed_description: '',
        issue_location: '',
      });
    } catch (error) {
      dispatch(showNotification({
        type: 'error',
        message: error.message || 'Failed to create complaint',
      }));
    } finally {
      setLoading(false);
    }
  };

  const handlePDFUpload = async (file) => {
    setLoading(true);
    try {
      const result = await dispatch(uploadPDF(file)).unwrap();
      dispatch(showNotification({
        type: 'success',
        message: 'PDF parsed successfully',
      }));
      setCurrentComplaintId(result.complaint_id);
      setFormTab('assessment');
    } catch (error) {
      dispatch(showNotification({
        type: 'error',
        message: error.message || 'Failed to upload PDF',
      }));
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="max-w-6xl mx-auto">
      {/* Header */}
      <div className="mb-6">
        <h1 className="text-3xl font-bold text-gray-900">Log Customer Complaint</h1>
        <p className="text-gray-500 mt-1">Submit a new complaint or upload PDF documentation</p>
      </div>

      {/* Tabs */}
      <div className="flex gap-4 mb-6">
        <button
          onClick={() => setFormTab('form')}
          className={`flex items-center gap-2 px-6 py-3 rounded-lg font-medium transition-colors ${
            formTab === 'form'
              ? 'bg-blue-600 text-white'
              : 'bg-white text-gray-700 border border-gray-200 hover:border-gray-300'
          }`}
        >
          <FormIcon size={20} />
          Direct Entry
        </button>
        <button
          onClick={() => setFormTab('pdf')}
          className={`flex items-center gap-2 px-6 py-3 rounded-lg font-medium transition-colors ${
            formTab === 'pdf'
              ? 'bg-blue-600 text-white'
              : 'bg-white text-gray-700 border border-gray-200 hover:border-gray-300'
          }`}
        >
          <FileText size={20} />
          Upload PDF
        </button>
        {currentComplaintId && (
          <button
            onClick={() => setFormTab('assessment')}
            className={`flex items-center gap-2 px-6 py-3 rounded-lg font-medium transition-colors ${
              formTab === 'assessment'
                ? 'bg-blue-600 text-white'
                : 'bg-white text-gray-700 border border-gray-200 hover:border-gray-300'
            }`}
          >
            AI Assessment
          </button>
        )}
      </div>

      {/* Form Tab */}
      {formTab === 'form' && (
        <form onSubmit={handleFormSubmit} className="bg-white rounded-lg shadow p-8">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            {/* Complaint Type */}
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Complaint Type <span className="text-red-500">*</span>
              </label>
              <select
                name="complaint_type"
                value={formData.complaint_type}
                onChange={handleInputChange}
                required
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              >
                <option value="">Select Type</option>
                <option value="Product Quality">Product Quality</option>
                <option value="Safety">Safety</option>
                <option value="Efficacy">Efficacy</option>
                <option value="Documentation">Documentation</option>
                <option value="Packaging">Packaging</option>
                <option value="Adverse Event">Adverse Event</option>
              </select>
            </div>

            {/* Product Name */}
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Product Name <span className="text-red-500">*</span>
              </label>
              <input
                type="text"
                name="product_name"
                value={formData.product_name}
                onChange={handleInputChange}
                required
                placeholder="e.g., Ibuprofen 400mg"
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              />
            </div>

            {/* Batch Number */}
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Batch/Lot Number
              </label>
              <input
                type="text"
                name="batch_lot_number"
                value={formData.batch_lot_number}
                onChange={handleInputChange}
                placeholder="e.g., B2024001"
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              />
            </div>

            {/* Product Code */}
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Product Code
              </label>
              <input
                type="text"
                name="product_code"
                value={formData.product_code}
                onChange={handleInputChange}
                placeholder="e.g., IBU-001"
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              />
            </div>

            {/* Customer Name */}
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Customer Name <span className="text-red-500">*</span>
              </label>
              <input
                type="text"
                name="customer_name"
                value={formData.customer_name}
                onChange={handleInputChange}
                required
                placeholder="Full name"
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              />
            </div>

            {/* Customer Email */}
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Email
              </label>
              <input
                type="email"
                name="customer_email"
                value={formData.customer_email}
                onChange={handleInputChange}
                placeholder="customer@example.com"
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              />
            </div>

            {/* Phone */}
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Phone
              </label>
              <input
                type="tel"
                name="customer_phone"
                value={formData.customer_phone}
                onChange={handleInputChange}
                placeholder="+1 (555) 000-0000"
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              />
            </div>

            {/* Location */}
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Location
              </label>
              <input
                type="text"
                name="customer_location"
                value={formData.customer_location}
                onChange={handleInputChange}
                placeholder="City, State"
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              />
            </div>
          </div>

          {/* Description */}
          <div className="mt-6">
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Complaint Description <span className="text-red-500">*</span>
            </label>
            <textarea
              name="description"
              value={formData.description}
              onChange={handleInputChange}
              required
              rows={4}
              placeholder="Brief description of the complaint"
              className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            />
          </div>

          {/* Detailed Description */}
          <div className="mt-4">
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Detailed Description
            </label>
            <textarea
              name="detailed_description"
              value={formData.detailed_description}
              onChange={handleInputChange}
              rows={6}
              placeholder="Provide detailed information about the issue, symptoms, and timeline"
              className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            />
          </div>

          {/* Issue Location */}
          <div className="mt-4">
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Issue Location
            </label>
            <input
              type="text"
              name="issue_location"
              value={formData.issue_location}
              onChange={handleInputChange}
              placeholder="Where was the issue discovered?"
              className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            />
          </div>

          {/* Submit Button */}
          <div className="mt-8 flex gap-4">
            <button
              type="submit"
              disabled={loading}
              className="bg-blue-600 text-white px-6 py-2 rounded-lg hover:bg-blue-700 transition-colors font-medium disabled:opacity-50"
            >
              {loading ? 'Creating...' : 'Submit Complaint'}
            </button>
            <button
              type="button"
              onClick={() => navigate('/')}
              className="bg-gray-200 text-gray-700 px-6 py-2 rounded-lg hover:bg-gray-300 transition-colors font-medium"
            >
              Cancel
            </button>
          </div>
        </form>
      )}

      {/* PDF Tab */}
      {formTab === 'pdf' && (
        <PDFUpload onUpload={handlePDFUpload} loading={loading} />
      )}

      {/* Assessment Tab */}
      {formTab === 'assessment' && currentComplaintId && (
        <RiskAssessmentPanel complaintId={currentComplaintId} />
      )}
    </div>
  );
}
