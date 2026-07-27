import React, { useEffect } from 'react';
import { useDispatch, useSelector } from 'react-redux';
import { runRiskAssessment } from '../redux/slices/assessmentSlice';
import { AlertCircle, CheckCircle, AlertTriangle, Zap } from 'lucide-react';
import { Loader } from 'lucide-react';

const riskConfig = {
  Critical: {
    icon: AlertTriangle,
    color: 'bg-red-100 text-red-800 border-red-300',
    bgColor: 'bg-red-50',
    textColor: 'text-red-900',
    badgeColor: 'bg-red-600',
  },
  High: {
    icon: AlertCircle,
    color: 'bg-orange-100 text-orange-800 border-orange-300',
    bgColor: 'bg-orange-50',
    textColor: 'text-orange-900',
    badgeColor: 'bg-orange-600',
  },
  Medium: {
    icon: AlertCircle,
    color: 'bg-yellow-100 text-yellow-800 border-yellow-300',
    bgColor: 'bg-yellow-50',
    textColor: 'text-yellow-900',
    badgeColor: 'bg-yellow-600',
  },
  Low: {
    icon: CheckCircle,
    color: 'bg-green-100 text-green-800 border-green-300',
    bgColor: 'bg-green-50',
    textColor: 'text-green-900',
    badgeColor: 'bg-green-600',
  },
};

export default function RiskAssessmentPanel({ complaintId }) {
  const dispatch = useDispatch();
  const { assessment, loading, error } = useSelector(state => state.assessment);

  useEffect(() => {
    if (complaintId) {
      dispatch(runRiskAssessment(complaintId));
    }
  }, [dispatch, complaintId]);

  if (loading) {
    return (
      <div className="bg-white rounded-lg shadow p-8 flex flex-col items-center justify-center min-h-96">
        <Loader className="animate-spin text-blue-600 mb-4" size={32} />
        <p className="text-gray-600">Running AI risk assessment...</p>
      </div>
    );
  }

  if (error) {
    return (
      <div className="bg-white rounded-lg shadow p-8 border-l-4 border-red-500">
        <h3 className="text-lg font-semibold text-red-900 mb-2">Assessment Failed</h3>
        <p className="text-red-700">{error.message || 'An error occurred during assessment'}</p>
      </div>
    );
  }

  if (!assessment) {
    return (
      <div className="bg-white rounded-lg shadow p-8 text-center">
        <p className="text-gray-500">No assessment available</p>
      </div>
    );
  }

  const config = riskConfig[assessment.risk_level] || riskConfig.Medium;
  const IconComponent = config.icon;

  return (
    <div className="space-y-6">
      {/* Main Risk Level Card */}
      <div className={`${config.bgColor} border-l-4 ${config.color.split(' ')[0]} rounded-lg shadow p-8`}>
        <div className="flex items-start justify-between mb-6">
          <div>
            <div className="flex items-center gap-3 mb-4">
              <IconComponent size={32} className={config.textColor} />
              <h2 className={`text-3xl font-bold ${config.textColor}`}>
                {assessment.risk_level} Risk
              </h2>
            </div>
            <p className={`text-sm ${config.textColor} opacity-75`}>
              Risk Score: {(assessment.risk_score * 100).toFixed(1)}%
            </p>
          </div>
          <span className={`${config.badgeColor} text-white px-4 py-2 rounded-full text-sm font-semibold`}>
            {assessment.risk_level}
          </span>
        </div>

        {/* Reasoning */}
        <div className={`${config.bgColor} rounded border border-current border-opacity-20 p-4`}>
          <h3 className={`font-semibold ${config.textColor} mb-2`}>Assessment Reasoning</h3>
          <p className={config.textColor}>{assessment.reasoning}</p>
        </div>
      </div>

      {/* Key Concerns */}
      {assessment.key_concerns && assessment.key_concerns.length > 0 && (
        <div className="bg-white rounded-lg shadow p-6">
          <h3 className="text-lg font-semibold text-gray-900 mb-4 flex items-center gap-2">
            <AlertCircle size={20} className="text-red-600" />
            Key Concerns
          </h3>
          <ul className="space-y-3">
            {assessment.key_concerns.map((concern, idx) => (
              <li key={idx} className="flex gap-3">
                <div className="w-2 h-2 bg-red-600 rounded-full mt-2 flex-shrink-0"></div>
                <span className="text-gray-700">{concern}</span>
              </li>
            ))}
          </ul>
        </div>
      )}

      {/* Recommendations */}
      {assessment.recommendations && assessment.recommendations.length > 0 && (
        <div className="bg-white rounded-lg shadow p-6">
          <h3 className="text-lg font-semibold text-gray-900 mb-4 flex items-center gap-2">
            <Zap size={20} className="text-blue-600" />
            Recommended Actions
          </h3>
          <ul className="space-y-3">
            {assessment.recommendations.map((rec, idx) => (
              <li key={idx} className="flex gap-3">
                <div className="w-2 h-2 bg-blue-600 rounded-full mt-2 flex-shrink-0"></div>
                <span className="text-gray-700">{rec}</span>
              </li>
            ))}
          </ul>
        </div>
      )}

      {/* Risk Score Breakdown */}
      <div className="bg-white rounded-lg shadow p-6">
        <h3 className="text-lg font-semibold text-gray-900 mb-6">Risk Score Breakdown</h3>
        
        <div className="space-y-4">
          {/* Overall Score Bar */}
          <div>
            <div className="flex justify-between mb-2">
              <span className="text-sm font-medium text-gray-700">Overall Risk</span>
              <span className="text-sm font-bold text-gray-900">
                {(assessment.risk_score * 100).toFixed(1)}%
              </span>
            </div>
            <div className="w-full h-3 bg-gray-200 rounded-full overflow-hidden">
              <div
                className={`h-full transition-all duration-300 ${
                  assessment.risk_score >= 0.75
                    ? 'bg-red-600'
                    : assessment.risk_score >= 0.5
                    ? 'bg-orange-600'
                    : assessment.risk_score >= 0.25
                    ? 'bg-yellow-600'
                    : 'bg-green-600'
                }`}
                style={{ width: `${assessment.risk_score * 100}%` }}
              ></div>
            </div>
          </div>

          {/* Risk Level Legend */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mt-6 pt-6 border-t border-gray-200">
            <div className="text-center">
              <div className="w-3 h-3 bg-red-600 rounded-full mx-auto mb-2"></div>
              <p className="text-xs text-gray-600">Critical: 75-100%</p>
            </div>
            <div className="text-center">
              <div className="w-3 h-3 bg-orange-600 rounded-full mx-auto mb-2"></div>
              <p className="text-xs text-gray-600">High: 50-75%</p>
            </div>
            <div className="text-center">
              <div className="w-3 h-3 bg-yellow-600 rounded-full mx-auto mb-2"></div>
              <p className="text-xs text-gray-600">Medium: 25-50%</p>
            </div>
            <div className="text-center">
              <div className="w-3 h-3 bg-green-600 rounded-full mx-auto mb-2"></div>
              <p className="text-xs text-gray-600">Low: 0-25%</p>
            </div>
          </div>
        </div>
      </div>

      {/* Next Steps */}
      <div className="bg-blue-50 border border-blue-200 rounded-lg p-6">
        <h3 className="font-semibold text-blue-900 mb-3">Next Steps</h3>
        <ul className="space-y-2 text-sm text-blue-800">
          <li>✓ Review assessment with quality team</li>
          <li>✓ If Critical/High risk: Escalate immediately</li>
          <li>✓ Assign to appropriate department</li>
          <li>✓ Document investigation findings</li>
        </ul>
      </div>
    </div>
  );
}
