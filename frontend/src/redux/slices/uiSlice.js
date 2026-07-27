import { createSlice } from '@reduxjs/toolkit';

const initialState = {
  sidebarOpen: true,
  theme: localStorage.getItem('theme') || 'light',
  modal: {
    isOpen: false,
    type: null,
    data: null,
  },
  notification: {
    isOpen: false,
    type: 'info',
    message: '',
  },
};

const uiSlice = createSlice({
  name: 'ui',
  initialState,
  reducers: {
    toggleSidebar: (state) => {
      state.sidebarOpen = !state.sidebarOpen;
    },
    setSidebarOpen: (state, action) => {
      state.sidebarOpen = action.payload;
    },
    setTheme: (state, action) => {
      state.theme = action.payload;
      localStorage.setItem('theme', action.payload);
    },
    openModal: (state, action) => {
      state.modal = {
        isOpen: true,
        type: action.payload.type,
        data: action.payload.data || null,
      };
    },
    closeModal: (state) => {
      state.modal = {
        isOpen: false,
        type: null,
        data: null,
      };
    },
    showNotification: (state, action) => {
      state.notification = {
        isOpen: true,
        type: action.payload.type || 'info',
        message: action.payload.message,
      };
    },
    closeNotification: (state) => {
      state.notification = {
        isOpen: false,
        type: 'info',
        message: '',
      };
    },
  },
});

export const {
  toggleSidebar,
  setSidebarOpen,
  setTheme,
  openModal,
  closeModal,
  showNotification,
  closeNotification,
} = uiSlice.actions;

export default uiSlice.reducer;
