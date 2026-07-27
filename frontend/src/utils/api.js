"""API client for communicating with FastAPI backend."""

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000/api';

/**
 * Make API request with error handling
 */
async function apiRequest(endpoint, options = {}) {
  const url = `${API_BASE_URL}${endpoint}`;
  
  const defaultOptions = {
    headers: {
      'Content-Type': 'application/json',
    },
  };

  try {
    const response = await fetch(url, {
      ...defaultOptions,
      ...options,
      headers: {
        ...defaultOptions.headers,
        ...options.headers,
      },
    });

    // Handle non-JSON responses
    let data;
    const contentType = response.headers.get('content-type');
    if (contentType && contentType.includes('application/json')) {
      data = await response.json();
    } else {
      data = await response.text();
    }

    if (!response.ok) {
      throw new Error(data.message || `HTTP ${response.status}`);
    }

    return data;
  } catch (error) {
    console.error(`[v0] API Error on ${endpoint}:`, error);
    throw error;
  }
}

/**
 * Complaint APIs
 */
export const ComplaintAPI = {
  // Get all complaints with pagination
  async getComplaints(page = 1, pageSize = 10, filters = {}) {
    const params = new URLSearchParams({
      page,
      page_size: pageSize,
      ...filters,
    });
    return apiRequest(`/complaints?${params}`);
  },

  // Get single complaint by ID
  async getComplaint(complaintId) {
    return apiRequest(`/complaints/${complaintId}`);
  },

  // Create new complaint
  async createComplaint(data) {
    return apiRequest('/complaints', {
      method: 'POST',
      body: JSON.stringify(data),
    });
  },

  // Update complaint
  async updateComplaint(complaintId, data) {
    return apiRequest(`/complaints/${complaintId}`, {
      method: 'PUT',
      body: JSON.stringify(data),
    });
  },

  // Delete complaint
  async deleteComplaint(complaintId) {
    return apiRequest(`/complaints/${complaintId}`, {
      method: 'DELETE',
    });
  },

  // Get complaint statistics
  async getStatistics() {
    return apiRequest('/complaints/statistics');
  },
};

/**
 * PDF Upload APIs
 */
export const PDFApi = {
  // Upload and parse PDF
  async uploadPDF(file) {
    const formData = new FormData();
    formData.append('file', file);

    return fetch(`${API_BASE_URL}/pdf/parse`, {
      method: 'POST',
      body: formData,
    })
      .then(res => res.json())
      .then(data => {
        if (!data.status === 'success') {
          throw new Error(data.message || 'PDF parsing failed');
        }
        return data;
      });
  },
};

/**
 * Risk Assessment APIs
 */
export const AssessmentAPI = {
  // Get risk assessment for complaint
  async assessRisk(complaintData) {
    return apiRequest('/assessment/risk', {
      method: 'POST',
      body: JSON.stringify(complaintData),
    });
  },

  // Get assessment by ID
  async getAssessment(assessmentId) {
    return apiRequest(`/assessment/${assessmentId}`);
  },
};

/**
 * Health Check
 */
export const HealthAPI = {
  async checkHealth() {
    try {
      const response = await fetch(`${API_BASE_URL}/health`);
      return response.ok;
    } catch {
      return false;
    }
  },
};

export default {
  ComplaintAPI,
  PDFApi,
  AssessmentAPI,
  HealthAPI,
};
