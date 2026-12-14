import React, { useState, useRef } from 'react';
import { formatFileSize } from '../utils/format';

interface UploadScreenProps {
  onImageUpload: (file: File) => void;
  loading: boolean;
}

const UploadScreen: React.FC<UploadScreenProps> = ({ onImageUpload, loading }) => {
  const [dragActive, setDragActive] = useState(false);
  const [preview, setPreview] = useState<string | null>(null);
  const [selectedFile, setSelectedFile] = useState<File | null>(null);
  const fileInputRef = useRef<HTMLInputElement>(null);

  const handleDrag = (e: React.DragEvent) => {
    e.preventDefault();
    e.stopPropagation();
    if (e.type === 'dragenter' || e.type === 'dragover') {
      setDragActive(true);
    } else if (e.type === 'dragleave') {
      setDragActive(false);
    }
  };

  const handleDrop = (e: React.DragEvent) => {
    e.preventDefault();
    e.stopPropagation();
    setDragActive(false);
    
    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      handleFile(e.dataTransfer.files[0]);
    }
  };

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    e.preventDefault();
    if (e.target.files && e.target.files[0]) {
      handleFile(e.target.files[0]);
    }
  };

  const handleFile = (file: File) => {
    // Validate file type
    if (!file.type.startsWith('image/')) {
      alert('Please upload an image file (JPEG, PNG, etc.)');
      return;
    }

    // Validate file size (max 10MB)
    if (file.size > 10 * 1024 * 1024) {
      alert('File size must be less than 10MB');
      return;
    }

    setSelectedFile(file);
    
    // Create preview
    const reader = new FileReader();
    reader.onloadend = () => {
      setPreview(reader.result as string);
    };
    reader.readAsDataURL(file);
  };

  const handleAnalyze = () => {
    if (selectedFile) {
      onImageUpload(selectedFile);
    }
  };

  const handleReset = () => {
    setSelectedFile(null);
    setPreview(null);
    if (fileInputRef.current) {
      fileInputRef.current.value = '';
    }
  };

  if (loading) {
    return (
      <div className="bg-white rounded-xl shadow-lg p-8">
        <div className="text-center">
          <div className="inline-block animate-spin rounded-full h-16 w-16 border-b-2 border-primary-600 mb-4"></div>
          <h3 className="text-xl font-semibold text-gray-800 mb-2">Analyzing your food...</h3>
          <p className="text-gray-600">Our AI is identifying the food item and calculating nutrition</p>
          <div className="mt-6 max-w-md mx-auto bg-gray-100 rounded-full h-2 overflow-hidden">
            <div className="bg-primary-600 h-full rounded-full animate-pulse" style={{ width: '70%' }}></div>
          </div>
        </div>
      </div>
    );
  }

  if (preview && selectedFile) {
    return (
      <div className="bg-white rounded-xl shadow-lg p-6">
        <h2 className="text-2xl font-bold text-gray-800 mb-6">📸 Review Your Image</h2>
        
        <div className="mb-6">
          <img 
            src={preview} 
            alt="Preview" 
            className="w-full max-h-96 object-contain rounded-lg border-2 border-gray-200"
          />
        </div>
        
        <div className="bg-gray-50 rounded-lg p-4 mb-6">
          <div className="flex items-center justify-between text-sm">
            <div>
              <p className="font-medium text-gray-700">{selectedFile.name}</p>
              <p className="text-gray-500 mt-1">{formatFileSize(selectedFile.size)}</p>
            </div>
            <button
              onClick={handleReset}
              className="text-primary-600 hover:text-primary-700 font-medium"
            >
              Change Image
            </button>
          </div>
        </div>
        
        <button
          onClick={handleAnalyze}
          className="w-full bg-primary-600 hover:bg-primary-700 text-white font-semibold py-4 px-6 rounded-lg transition-colors shadow-md hover:shadow-lg"
        >
          🔍 Analyze Food & Get Nutrition
        </button>
      </div>
    );
  }

  return (
    <div className="bg-white rounded-xl shadow-lg p-8">
      <h2 className="text-2xl font-bold text-gray-800 mb-2 text-center">
        Upload a Food Image
      </h2>
      <p className="text-gray-600 mb-8 text-center">
        Take a photo or upload an image of your meal to get instant nutritional analysis
      </p>
      
      <div
        onDragEnter={handleDrag}
        onDragLeave={handleDrag}
        onDragOver={handleDrag}
        onDrop={handleDrop}
        className={`border-2 border-dashed rounded-xl p-12 text-center transition-all ${
          dragActive 
            ? 'border-primary-500 bg-primary-50' 
            : 'border-gray-300 hover:border-primary-400'
        }`}
      >
        <input
          ref={fileInputRef}
          type="file"
          accept="image/*"
          onChange={handleChange}
          className="hidden"
          id="file-upload"
        />
        
        <div className="text-6xl mb-4">📸</div>
        
        <p className="text-lg font-medium text-gray-700 mb-2">
          Drag and drop your food image here
        </p>
        <p className="text-sm text-gray-500 mb-6">
          or
        </p>
        
        <label
          htmlFor="file-upload"
          className="inline-block bg-primary-600 hover:bg-primary-700 text-white font-semibold py-3 px-6 rounded-lg cursor-pointer transition-colors"
        >
          Browse Files
        </label>
        
        <p className="text-xs text-gray-400 mt-6">
          Supported formats: JPEG, PNG, WebP • Max size: 10MB
        </p>
      </div>
      
      <div className="mt-8 bg-blue-50 border border-blue-200 rounded-lg p-4">
        <h4 className="font-semibold text-blue-900 mb-2">💡 Tips for best results:</h4>
        <ul className="text-sm text-blue-800 space-y-1">
          <li>• Take photo from directly above the food</li>
          <li>• Ensure good lighting</li>
          <li>• Keep the food in the center of the frame</li>
          <li>• One food item at a time works best</li>
        </ul>
      </div>
    </div>
  );
};

export default UploadScreen;
