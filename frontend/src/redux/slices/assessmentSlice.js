import { createSlice, createAsyncThunk } from '@reduxjs/toolkit';
import axios from 'axios';

const API_BASE = process.env.REACT_APP_API_URL || 'http://localhost:8000/api';

export const runRiskAssessment = createAsyncThunk(
  'assessment/runRiskAssessment',
  async (complaintId, { rejectWithValue }) => {
    try {
      const response = await axios.post(
        `${API_BASE}/complaints/${complaintId}/assess-risk`
      );
      return response.data;
    } catch (error) {
      return rejectWithValue(error.response?.data || 'Risk assessment failed');
    }
  }
);

const initialState = {
  assessment: null,
  loading: false,
  error: null,
  assessmentHistory: [],
};

const assessmentSlice = createSlice({
  name: 'assessment',
  initialState,
  reducers: {
    clearAssessment: (state) => {
      state.assessment = null;
    },
    clearError: (state) => {
      state.error = null;
    },
  },
  extraReducers: (builder) => {
    builder
      .addCase(runRiskAssessment.pending, (state) => {
        state.loading = true;
        state.error = null;
      })
      .addCase(runRiskAssessment.fulfilled, (state, action) => {
        state.loading = false;
        state.assessment = action.payload;
        state.assessmentHistory.unshift({
          timestamp: new Date().toISOString(),
          result: action.payload,
        });
      })
      .addCase(runRiskAssessment.rejected, (state, action) => {
        state.loading = false;
        state.error = action.payload;
      });
  },
});

export const { clearAssessment, clearError } = assessmentSlice.actions;

export default assessmentSlice.reducer;
