import React, { useRef, useState, useEffect } from 'react';
import { Camera, Loader2, ScanLine, X, Zap } from 'lucide-react';

interface LiveDetectionProps {
  onDetectionComplete: (file: File, result?: any) => void;
  apiUrl: string;
}

interface DetectionResult {
  food_name: string;
  confidence: number;
  nutrition?: any;
}

const LiveDetection: React.FC<LiveDetectionProps> = ({ onDetectionComplete, apiUrl }) => {
  const [isActive, setIsActive] = useState(false);
  const [stream, setStream] = useState<MediaStream | null>(null);
  const [detecting, setDetecting] = useState(false);
  const [result, setResult] = useState<DetectionResult | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [countdown, setCountdown] = useState<number | null>(null);
  
  const videoRef = useRef<HTMLVideoElement>(null);
  const canvasRef = useRef<HTMLCanvasElement>(null);

  const startCamera = async () => {
    try {
      setError(null);
      const mediaStream = await navigator.mediaDevices.getUserMedia({
        video: {
          facingMode: 'environment', // Use back camera on mobile
          width: { ideal: 1280 },
          height: { ideal: 720 }
        }
      });
      
      setStream(mediaStream);
      setIsActive(true);
      
      // Wait for video to be ready
      setTimeout(() => {
        if (videoRef.current) {
          videoRef.current.srcObject = mediaStream;
        }
      }, 100);
    } catch (err) {
      console.error('Camera error:', err);
      setError('Unable to access camera. Please check permissions.');
    }
  };

  const stopCamera = () => {
    if (stream) {
      stream.getTracks().forEach(track => track.stop());
      setStream(null);
    }
    setIsActive(false);
    setResult(null);
    setError(null);
  };

  const captureAndDetect = async () => {
    if (!videoRef.current || !canvasRef.current || detecting) return;

    setDetecting(true);
    setError(null);
    setResult(null);

    // Countdown animation
    for (let i = 3; i > 0; i--) {
      setCountdown(i);
      await new Promise(resolve => setTimeout(resolve, 400));
    }
    setCountdown(null);

    try {
      const video = videoRef.current;
      const canvas = canvasRef.current;
      
      // Set canvas size to match video
      canvas.width = video.videoWidth;
      canvas.height = video.videoHeight;
      
      // Draw current frame
      const ctx = canvas.getContext('2d');
      if (ctx) {
        ctx.drawImage(video, 0, 0);
        
        // Convert to blob
        const blob = await new Promise<Blob>((resolve) => {
          canvas.toBlob((b) => resolve(b!), 'image/jpeg', 0.85);
        });

        // Create file from blob
        const file = new File([blob], `detection-${Date.now()}.jpg`, { type: 'image/jpeg' });

        // Send to backend
        const formData = new FormData();
        formData.append('file', file);

        const response = await fetch(`${apiUrl}/api/predict`, {
          method: 'POST',
          body: formData,
        });

        if (!response.ok) {
          throw new Error('Detection failed');
        }

        const data = await response.json();
        
        setResult({
          food_name: data.food_name,
          confidence: data.confidence,
          nutrition: data.nutrition
        });

        // Auto-use this result after 2 seconds if confident
        if (data.confidence > 0.7) {
          setTimeout(() => {
            onDetectionComplete(file, data);
          }, 2000);
        }
      }
    } catch (err: any) {
      console.error('Detection error:', err);
      setError(err.message || 'Detection failed. Please try again.');
    } finally {
      setDetecting(false);
    }
  };

  const useThisResult = async () => {
    if (!videoRef.current || !canvasRef.current) return;

    // Capture final frame
    const canvas = canvasRef.current;
    canvas.width = videoRef.current.videoWidth;
    canvas.height = videoRef.current.videoHeight;
    
    const ctx = canvas.getContext('2d');
    if (ctx) {
      ctx.drawImage(videoRef.current, 0, 0);
      
      const blob = await new Promise<Blob>((resolve) => {
        canvas.toBlob((b) => resolve(b!), 'image/jpeg', 0.9);
      });

      const file = new File([blob], `detection-${Date.now()}.jpg`, { type: 'image/jpeg' });
      onDetectionComplete(file, result);
      stopCamera();
    }
  };

  // Cleanup on unmount
  useEffect(() => {
    return () => {
      if (stream) {
        stream.getTracks().forEach(track => track.stop());
      }
    };
  }, [stream]);

  if (!isActive) {
    return (
      <div className="rounded-2xl border border-line bg-surface p-6 text-center">
        <div className="mx-auto flex h-16 w-16 items-center justify-center rounded-2xl bg-sage/50 text-botanical">
          <Camera size={28} strokeWidth={1.7} />
        </div>
        <h3 className="mt-4 text-lg font-semibold text-ink">Live Food Detection</h3>
        <p className="mt-2 text-sm leading-6 text-muted">
          Point your camera at food and get instant identification with nutrition info.
        </p>
        <button
          onClick={startCamera}
          className="mt-6 inline-flex h-11 items-center justify-center gap-2 rounded-xl bg-botanical px-6 text-sm font-semibold text-white transition-colors hover:bg-opacity-90"
        >
          <Zap size={16} />
          Start Live Detection
        </button>
      </div>
    );
  }

  return (
    <div className="rounded-2xl border border-line bg-surface p-4 shadow-subtle sm:p-6">
      <div className="relative overflow-hidden rounded-xl bg-black">
        {/* Video Stream */}
        <video
          ref={videoRef}
          autoPlay
          playsInline
          muted
          className="w-full"
          style={{ maxHeight: '500px' }}
        />
        
        {/* Hidden canvas for capture */}
        <canvas ref={canvasRef} className="hidden" />

        {/* Detection Guide Overlay */}
        <div className="absolute inset-0 flex items-center justify-center pointer-events-none">
          {/* Guide Box */}
          <div className="relative">
            <div 
              className={`w-64 h-64 sm:w-80 sm:h-80 border-4 rounded-2xl transition-all duration-300 ${
                detecting 
                  ? 'border-yellow-400 shadow-lg shadow-yellow-400/50' 
                  : result 
                    ? 'border-green-400 shadow-lg shadow-green-400/50'
                    : 'border-botanical/60 border-dashed'
              }`}
            />
            
            {/* Corner Markers */}
            <div className="absolute top-0 left-0 w-6 h-6 border-t-4 border-l-4 border-botanical" />
            <div className="absolute top-0 right-0 w-6 h-6 border-t-4 border-r-4 border-botanical" />
            <div className="absolute bottom-0 left-0 w-6 h-6 border-b-4 border-l-4 border-botanical" />
            <div className="absolute bottom-0 right-0 w-6 h-6 border-b-4 border-r-4 border-botanical" />
          </div>

          {/* Instructions */}
          {!detecting && !result && (
            <div className="absolute bottom-32 left-0 right-0 text-center">
              <p className="inline-block bg-black/70 backdrop-blur-sm px-4 py-2 rounded-full text-white text-sm font-medium">
                <ScanLine size={16} className="inline mr-2" />
                Frame food within the box
              </p>
            </div>
          )}

          {/* Countdown */}
          {countdown && (
            <div className="absolute inset-0 flex items-center justify-center">
              <div className="text-8xl font-bold text-white animate-ping">
                {countdown}
              </div>
            </div>
          )}

          {/* Detecting Status */}
          {detecting && !countdown && (
            <div className="absolute top-4 left-4 right-4 flex justify-center">
              <div className="bg-yellow-500/90 backdrop-blur-sm px-4 py-2 rounded-lg flex items-center gap-2 text-white font-medium">
                <Loader2 size={18} className="animate-spin" />
                Analyzing food...
              </div>
            </div>
          )}

          {/* Result Overlay */}
          {result && !detecting && (
            <div className="absolute top-4 left-4 right-4">
              <div className="bg-green-500/95 backdrop-blur-sm p-4 rounded-xl text-white">
                <div className="flex items-start justify-between gap-3">
                  <div className="flex-1">
                    <p className="text-xs font-medium opacity-90">Detected:</p>
                    <p className="text-2xl font-bold capitalize mt-1">
                      {result.food_name}
                    </p>
                    <div className="mt-2 flex items-center gap-2">
                      <div className="flex-1 bg-white/20 rounded-full h-2 overflow-hidden">
                        <div 
                          className="bg-white h-full rounded-full transition-all duration-500"
                          style={{ width: `${result.confidence * 100}%` }}
                        />
                      </div>
                      <span className="text-sm font-semibold">
                        {(result.confidence * 100).toFixed(0)}%
                      </span>
                    </div>
                  </div>
                  <div className="text-3xl">🍽️</div>
                </div>
                
                {result.confidence > 0.7 && (
                  <p className="mt-3 text-xs opacity-90 text-center">
                    ✨ Auto-advancing in 2 seconds...
                  </p>
                )}
              </div>
            </div>
          )}
        </div>

        {/* Controls */}
        <div className="absolute bottom-6 left-0 right-0 px-4">
          <div className="flex items-center justify-center gap-3">
            {/* Close Button */}
            <button
              onClick={stopCamera}
              className="flex h-12 w-12 items-center justify-center rounded-full bg-black/60 backdrop-blur-sm text-white transition-colors hover:bg-black/80"
              aria-label="Close camera"
            >
              <X size={20} />
            </button>

            {/* Detect Button */}
            {!result && (
              <button
                onClick={captureAndDetect}
                disabled={detecting}
                className={`flex-1 max-w-xs h-14 rounded-full font-semibold text-white transition-all ${
                  detecting
                    ? 'bg-yellow-500 cursor-not-allowed'
                    : 'bg-botanical hover:bg-opacity-90 hover:scale-105 active:scale-95'
                }`}
              >
                {detecting ? (
                  <>
                    <Loader2 size={20} className="inline mr-2 animate-spin" />
                    Detecting...
                  </>
                ) : (
                  <>
                    <ScanLine size={20} className="inline mr-2" />
                    Detect Food
                  </>
                )}
              </button>
            )}

            {/* Use Result Button */}
            {result && !detecting && (
              <button
                onClick={useThisResult}
                className="flex-1 max-w-xs h-14 rounded-full bg-green-500 font-semibold text-white transition-all hover:bg-green-600 hover:scale-105 active:scale-95"
              >
                ✓ Use This Result
              </button>
            )}
          </div>
        </div>
      </div>

      {/* Error Message */}
      {error && (
        <div className="mt-4 rounded-lg bg-red-50 border border-red-200 p-3 text-sm text-red-800">
          <p className="font-medium">⚠️ {error}</p>
        </div>
      )}

      {/* Tips */}
      <div className="mt-4 rounded-lg bg-sage/30 border border-botanical/20 p-3 text-xs text-muted space-y-1">
        <p>💡 <strong>Tip:</strong> Good lighting improves accuracy</p>
        <p>📱 <strong>Note:</strong> First detection may take 30-60 seconds (server wake-up)</p>
      </div>
    </div>
  );
};

export default LiveDetection;
