import React, { useEffect } from 'react';
import { useDispatch, useSelector } from 'react-redux';
import { closeNotification } from '../../redux/slices/uiSlice';
import { CheckCircle, AlertCircle, X } from 'lucide-react';

export default function Toaster() {
  const dispatch = useDispatch();
  const { notification } = useSelector(state => state.ui);

  useEffect(() => {
    if (notification.isOpen) {
      const timer = setTimeout(() => {
        dispatch(closeNotification());
      }, 3000);
      return () => clearTimeout(timer);
    }
  }, [notification.isOpen, dispatch]);

  if (!notification.isOpen) return null;

  const bgColor = notification.type === 'success' ? 'bg-green-50 border-green-200' : 'bg-red-50 border-red-200';
  const textColor = notification.type === 'success' ? 'text-green-800' : 'text-red-800';
  const Icon = notification.type === 'success' ? CheckCircle : AlertCircle;

  return (
    <div className="fixed bottom-4 right-4 z-50">
      <div className={`${bgColor} border rounded-lg shadow-lg p-4 flex items-center gap-3 max-w-md`}>
        <Icon className={textColor} size={20} />
        <p className={textColor}>{notification.message}</p>
        <button
          onClick={() => dispatch(closeNotification())}
          className={`ml-2 ${textColor} hover:opacity-70`}
        >
          <X size={18} />
        </button>
      </div>
    </div>
  );
}
