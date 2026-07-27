import { configureStore } from '@reduxjs/toolkit';
import complaintReducer from './slices/complaintSlice';
import assessmentReducer from './slices/assessmentSlice';
import uiReducer from './slices/uiSlice';

export const store = configureStore({
  reducer: {
    complaints: complaintReducer,
    assessment: assessmentReducer,
    ui: uiReducer,
  },
});

export default store;
