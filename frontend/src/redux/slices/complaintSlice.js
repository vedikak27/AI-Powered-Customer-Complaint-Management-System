import { createSlice, createAsyncThunk } from '@reduxjs/toolkit';
import axios from 'axios';

const API_BASE = process.env.REACT_APP_API_URL || 'http://localhost:8000/api';

// Async thunks
export const createComplaint = createAsyncThunk(
  'complaints/create',
  async (complaintData, { rejectWithValue }) => {
    try {
      const response = await axios.post(`${API_BASE}/complaints`, complaintData);
      return response.data;
    } catch (error) {
      return rejectWithValue(error.response?.data || 'Failed to create complaint');
    }
  }
);

export const fetchComplaints = createAsyncThunk(
  'complaints/fetchAll',
  async (params, { rejectWithValue }) => {
    try {
      const response = await axios.get(`${API_BASE}/complaints`, { params });
      return response.data;
    } catch (error) {
      return rejectWithValue(error.response?.data || 'Failed to fetch complaints');
    }
  }
);

export const fetchComplaintById = createAsyncThunk(
  'complaints/fetchById',
  async (complaintId, { rejectWithValue }) => {
    try {
      const response = await axios.get(`${API_BASE}/complaints/${complaintId}`);
      return response.data;
    } catch (error) {
      return rejectWithValue(error.response?.data || 'Failed to fetch complaint');
    }
  }
);

export const updateComplaint = createAsyncThunk(
  'complaints/update',
  async ({ complaintId, data }, { rejectWithValue }) => {
    try {
      const response = await axios.put(`${API_BASE}/complaints/${complaintId}`, data);
      return response.data;
    } catch (error) {
      return rejectWithValue(error.response?.data || 'Failed to update complaint');
    }
  }
);

export const uploadPDF = createAsyncThunk(
  'complaints/uploadPDF',
  async (file, { rejectWithValue }) => {
    try {
      const formData = new FormData();
      formData.append('file', file);
      
      const response = await axios.post(
        `${API_BASE}/complaints/parse-pdf`,
        formData,
        {
          headers: {
            'Content-Type': 'multipart/form-data',
          },
        }
      );
      return response.data;
    } catch (error) {
      return rejectWithValue(error.response?.data || 'Failed to upload PDF');
    }
  }
);

const initialState = {
  items: [],
  currentComplaint: null,
  loading: false,
  error: null,
  total: 0,
  page: 1,
  pageSize: 10,
  filters: {
    status: null,
    riskLevel: null,
  },
};

const complaintSlice = createSlice({
  name: 'complaints',
  initialState,
  reducers: {
    setCurrentComplaint: (state, action) => {
      state.currentComplaint = action.payload;
    },
    clearCurrentComplaint: (state) => {
      state.currentComplaint = null;
    },
    setFilter: (state, action) => {
      state.filters = { ...state.filters, ...action.payload };
    },
    clearError: (state) => {
      state.error = null;
    },
  },
  extraReducers: (builder) => {
    // Create complaint
    builder
      .addCase(createComplaint.pending, (state) => {
        state.loading = true;
        state.error = null;
      })
      .addCase(createComplaint.fulfilled, (state, action) => {
        state.loading = false;
        state.currentComplaint = action.payload;
        state.items.unshift(action.payload);
      })
      .addCase(createComplaint.rejected, (state, action) => {
        state.loading = false;
        state.error = action.payload;
      });

    // Fetch complaints
    builder
      .addCase(fetchComplaints.pending, (state) => {
        state.loading = true;
        state.error = null;
      })
      .addCase(fetchComplaints.fulfilled, (state, action) => {
        state.loading = false;
        state.items = action.payload.complaints;
        state.total = action.payload.total;
        state.page = action.payload.page;
        state.pageSize = action.payload.page_size;
      })
      .addCase(fetchComplaints.rejected, (state, action) => {
        state.loading = false;
        state.error = action.payload;
      });

    // Fetch single complaint
    builder
      .addCase(fetchComplaintById.pending, (state) => {
        state.loading = true;
        state.error = null;
      })
      .addCase(fetchComplaintById.fulfilled, (state, action) => {
        state.loading = false;
        state.currentComplaint = action.payload;
      })
      .addCase(fetchComplaintById.rejected, (state, action) => {
        state.loading = false;
        state.error = action.payload;
      });

    // Update complaint
    builder
      .addCase(updateComplaint.pending, (state) => {
        state.loading = true;
        state.error = null;
      })
      .addCase(updateComplaint.fulfilled, (state, action) => {
        state.loading = false;
        state.currentComplaint = action.payload;
        const index = state.items.findIndex(c => c.id === action.payload.id);
        if (index !== -1) {
          state.items[index] = action.payload;
        }
      })
      .addCase(updateComplaint.rejected, (state, action) => {
        state.loading = false;
        state.error = action.payload;
      });

    // Upload PDF
    builder
      .addCase(uploadPDF.pending, (state) => {
        state.loading = true;
        state.error = null;
      })
      .addCase(uploadPDF.fulfilled, (state, action) => {
        state.loading = false;
        state.currentComplaint = action.payload.complaint;
        state.items.unshift(action.payload.complaint);
      })
      .addCase(uploadPDF.rejected, (state, action) => {
        state.loading = false;
        state.error = action.payload;
      });
  },
});

export const {
  setCurrentComplaint,
  clearCurrentComplaint,
  setFilter,
  clearError,
} = complaintSlice.actions;

export default complaintSlice.reducer;
