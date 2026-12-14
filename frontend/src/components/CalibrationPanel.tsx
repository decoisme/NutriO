import React, { useState } from 'react';
import { CalibrationData } from '../types';

interface CalibrationPanelProps {
  currentPortion: number;
  onCalibrate: (data: CalibrationData) => void;
  onClose: () => void;
  loading: boolean;
}

const CalibrationPanel: React.FC<CalibrationPanelProps> = ({
  currentPortion,
  onCalibrate,
  onClose,
  loading
}) => {
  const [referenceObject, setReferenceObject] = useState<CalibrationData['reference_object']>('coin');
  const [referenceSize, setReferenceSize] = useState<string>('24'); // default coin diameter
  const [manualWeight, setManualWeight] = useState<string>(currentPortion.toString());

  const referenceObjects = [
    { value: 'coin', label: '🪙 Coin', description: 'Standard coin diameter (20-25mm)', defaultSize: '24' },
    { value: 'credit_card', label: '💳 Credit Card', description: '85.6mm × 53.98mm', defaultSize: '85.6' },
    { value: 'hand', label: '✋ Hand', description: 'Hand width (7-10cm)', defaultSize: '80' },
    { value: 'plate', label: '🍽️ Plate', description: 'Plate diameter (20-30cm)', defaultSize: '250' },
    { value: 'manual', label: '⚖️ Manual', description: 'Enter exact weight', defaultSize: '' }
  ];

  const handleObjectChange = (value: CalibrationData['reference_object']) => {
    setReferenceObject(value);
    const obj = referenceObjects.find(o => o.value === value);
    if (obj && obj.defaultSize) {
      setReferenceSize(obj.defaultSize);
    }
  };

  const handleSubmit = () => {
    const calibrationData: CalibrationData = {
      reference_object: referenceObject
    };

    if (referenceObject === 'manual') {
      calibrationData.manual_weight_g = parseFloat(manualWeight);
    } else {
      calibrationData.reference_size_mm = parseFloat(referenceSize);
    }

    onCalibrate(calibrationData);
  };

  const isValid = referenceObject === 'manual' 
    ? manualWeight && parseFloat(manualWeight) > 0
    : referenceSize && parseFloat(referenceSize) > 0;

  return (
    <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center p-4 z-50">
      <div className="bg-white rounded-xl shadow-2xl max-w-md w-full max-h-[90vh] overflow-y-auto">
        <div className="sticky top-0 bg-white border-b px-6 py-4 flex items-center justify-between">
          <h3 className="text-xl font-bold text-gray-800">📏 Calibrate Portion Size</h3>
          <button
            onClick={onClose}
            disabled={loading}
            className="text-gray-400 hover:text-gray-600 text-2xl leading-none"
          >
            ×
          </button>
        </div>

        <div className="p-6 space-y-6">
          <div>
            <p className="text-sm text-gray-600 mb-4">
              Improve portion estimation accuracy by using a reference object or entering the exact weight.
            </p>
            <div className="bg-blue-50 border border-blue-200 rounded-lg p-3 text-sm text-blue-800">
              <p className="font-medium">Current estimate: {currentPortion}g</p>
            </div>
          </div>

          {/* Reference Object Selection */}
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-3">
              Choose Calibration Method:
            </label>
            <div className="space-y-2">
              {referenceObjects.map((obj) => (
                <label
                  key={obj.value}
                  className={`flex items-start p-3 border-2 rounded-lg cursor-pointer transition-all ${
                    referenceObject === obj.value
                      ? 'border-primary-500 bg-primary-50'
                      : 'border-gray-200 hover:border-gray-300'
                  }`}
                >
                  <input
                    type="radio"
                    name="reference"
                    value={obj.value}
                    checked={referenceObject === obj.value}
                    onChange={(e) => handleObjectChange(e.target.value as CalibrationData['reference_object'])}
                    className="mt-1"
                  />
                  <div className="ml-3 flex-1">
                    <div className="font-medium text-gray-800">{obj.label}</div>
                    <div className="text-sm text-gray-600">{obj.description}</div>
                  </div>
                </label>
              ))}
            </div>
          </div>

          {/* Input Fields */}
          {referenceObject === 'manual' ? (
            <div>
              <label htmlFor="manual-weight" className="block text-sm font-medium text-gray-700 mb-2">
                Enter Actual Weight (grams):
              </label>
              <input
                id="manual-weight"
                type="number"
                min="1"
                step="1"
                value={manualWeight}
                onChange={(e) => setManualWeight(e.target.value)}
                className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
                placeholder="e.g., 180"
              />
              <p className="mt-2 text-xs text-gray-500">
                Use a food scale for accurate measurement
              </p>
            </div>
          ) : (
            <div>
              <label htmlFor="reference-size" className="block text-sm font-medium text-gray-700 mb-2">
                Reference Size (mm):
              </label>
              <input
                id="reference-size"
                type="number"
                min="1"
                step="0.1"
                value={referenceSize}
                onChange={(e) => setReferenceSize(e.target.value)}
                className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
                placeholder="e.g., 24"
              />
              <p className="mt-2 text-xs text-gray-500">
                Measure or enter the known dimension of your reference object
              </p>
            </div>
          )}

          {/* Instructions */}
          {referenceObject !== 'manual' && (
            <div className="bg-gray-50 rounded-lg p-4 text-sm text-gray-700">
              <p className="font-medium mb-2">📸 How to use:</p>
              <ol className="list-decimal list-inside space-y-1">
                <li>Place the reference object next to your food</li>
                <li>Measure or enter its size</li>
                <li>Our AI will calculate the correct portion</li>
              </ol>
            </div>
          )}

          {/* Action Buttons */}
          <div className="flex space-x-3 pt-4">
            <button
              onClick={onClose}
              disabled={loading}
              className="flex-1 bg-gray-200 hover:bg-gray-300 disabled:bg-gray-100 text-gray-800 font-semibold py-3 px-6 rounded-lg transition-colors"
            >
              Cancel
            </button>
            <button
              onClick={handleSubmit}
              disabled={loading || !isValid}
              className="flex-1 bg-primary-600 hover:bg-primary-700 disabled:bg-gray-400 text-white font-semibold py-3 px-6 rounded-lg transition-colors"
            >
              {loading ? 'Calibrating...' : 'Apply Calibration'}
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};

export default CalibrationPanel;
