import React, { useRef, useState, useEffect } from 'react';
import { Camera, Loader2, ScanLine, X, Zap, CheckCircle2, AlertCircle } from 'lucide-react';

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
      <div className="rounded-[1.5rem] border border-white/10 bg-white/[0.025] p-6 text-center shadow-subtle backdrop-blur-md">
        <div className="mx-auto flex h-16 w-16 items-center justify-center rounded-2xl border border-white/10 bg-white/[0.06] text-white shadow-sm">
          <Camera size={28} strokeWidth={1.7} />
        </div>
        <h3 className="mt-5 text-lg font-semibold tracking-tight text-ink">Live Food Detection</h3>
        <p className="mt-2 max-w-md mx-auto text-sm leading-6 text-muted">
          Point your camera at food and get instant identification with nutrition info.
        </p>
        <button
          onClick={startCamera}
          className="mt-6 inline-flex min-h-11 items-center justify-center gap-2 rounded-full bg-white px-6 text-sm font-semibold text-black transition-colors hover:bg-zinc-200"
        >
          <Zap size={16} strokeWidth={2} />
          Start Live Detection
        </button>
      </div>
    );
  }

  return (
    <div className="rounded-[1.5rem] border border-white/10 bg-white/[0.025] p-4 shadow-subtle backdrop-blur-md sm:p-6">
      <div className="relative overflow-hidden rounded-[1.25rem] bg-black/30">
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
                  ? 'border-white animate-pulse' 
                  : result 
                    ? 'border-white shadow-lg'
                    : 'border-white/40 border-dashed'
              }`}
            />
            
            {/* Corner Markers */}
            {!detecting && !result && (
              <>
                <div className="absolute -top-1 -left-1 w-8 h-8 border-t-4 border-l-4 border-white rounded-tl-lg" />
                <div className="absolute -top-1 -right-1 w-8 h-8 border-t-4 border-r-4 border-white rounded-tr-lg" />
                <div className="absolute -bottom-1 -left-1 w-8 h-8 border-b-4 border-l-4 border-white rounded-bl-lg" />
                <div className="absolute -bottom-1 -right-1 w-8 h-8 border-b-4 border-r-4 border-white rounded-br-lg" />
              </>
            )}
          </div>

          {/* Instructions */}
          {!detecting && !result && (
            <div className="absolute bottom-32 left-0 right-0 text-center px-4">
              <div className="inline-flex items-center gap-2 bg-surface/90 backdrop-blur-sm px-4 py-2 rounded-full border border-line shadow-subtle">
                <ScanLine size={16} className="text-botanical" />
                <span className="text-sm font-medium text-ink">Frame food within the box</span>
              </div>
            </div>
          )}

          {/* Countdown */}
          {countdown && (
            <div className="absolute inset-0 flex items-center justify-center bg-canvas/40 backdrop-blur-sm">
              <div className="text-9xl font-bold text-botanical animate-ping">
                {countdown}
              </div>
            </div>
          )}

          {/* Detecting Status */}
          {detecting && !countdown && (
            <div className="absolute top-4 left-4 right-4 flex justify-center">
              <div className="bg-surface/90 backdrop-blur-sm border border-botanical px-4 py-2 rounded-xl flex items-center gap-2 shadow-subtle">
                <Loader2 size={18} className="animate-spin text-botanical" />
                <span className="text-sm font-semibold text-ink">Analyzing food...</span>
              </div>
            </div>
          )}

          {/* Result Overlay */}
          {result && !detecting && (
            <div className="absolute top-4 left-4 right-4">
              <div className="bg-surface/95 backdrop-blur-sm border border-botanical rounded-xl p-4 shadow-subtle">
                <div className="flex items-start justify-between gap-3">
                  <div className="flex-1">
                    <div className="flex items-center gap-2">
                      <CheckCircle2 size={18} className="text-botanical shrink-0" />
                      <p className="text-xs font-semibold uppercase tracking-wider text-botanical">Detected</p>
                    </div>
                    <p className="text-2xl font-semibold capitalize mt-2 text-ink">
                      {result.food_name}
                    </p>
                    <div className="mt-3 flex items-center gap-3">
                      <div className="flex-1 bg-line rounded-full h-2 overflow-hidden">
                        <div 
                          className="bg-botanical h-full rounded-full transition-all duration-500"
                          style={{ width: `${result.confidence * 100}%` }}
                        />
                      </div>
                      <span className="text-sm font-semibold text-ink tabular-nums">
                        {(result.confidence * 100).toFixed(0)}%
                      </span>
                    </div>
                  </div>
                  <div className="text-3xl">🍽️</div>
                </div>
                
                {result.confidence > 0.7 && (
                  <p className="mt-3 text-xs text-muted text-center flex items-center justify-center gap-1">
                    <Zap size={12} className="text-botanical" />
                    Auto-advancing in 2 seconds...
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
              className="flex h-12 w-12 items-center justify-center rounded-xl bg-surface/90 backdrop-blur-sm border border-line text-ink transition-colors hover:bg-raised shadow-subtle"
              aria-label="Close camera"
            >
              <X size={20} strokeWidth={2} />
            </button>

            {/* Detect Button */}
            {!result && (
              <button
                onClick={captureAndDetect}
                disabled={detecting}
                className={`flex-1 max-w-xs min-h-12 rounded-xl font-semibold transition-all shadow-subtle ${
                  detecting
                    ? 'bg-sage border border-line text-muted cursor-not-allowed'
                    : 'bg-botanical border border-botanical text-canvas hover:bg-opacity-90'
                }`}
              >
                {detecting ? (
                  <span className="flex items-center justify-center gap-2">
                    <Loader2 size={18} className="animate-spin" />
                    Detecting...
                  </span>
                ) : (
                  <span className="flex items-center justify-center gap-2">
                    <ScanLine size={18} strokeWidth={2} />
                    Detect Food
                  </span>
                )}
              </button>
            )}

            {/* Use Result Button */}
            {result && !detecting && (
              <button
                onClick={useThisResult}
                className="flex-1 max-w-xs min-h-12 rounded-xl bg-botanical border border-botanical font-semibold text-canvas transition-all hover:bg-opacity-90 shadow-subtle"
              >
                <span className="flex items-center justify-center gap-2">
                  <CheckCircle2 size={18} strokeWidth={2} />
                  Use This Result
                </span>
              </button>
            )}
          </div>
        </div>
      </div>

      {/* Error Message */}
      {error && (
        <div className="mt-4 rounded-xl border border-danger/30 bg-surface p-4 shadow-subtle">
          <div className="flex gap-3">
            <AlertCircle size={18} className="shrink-0 text-danger mt-0.5" />
            <div>
              <p className="text-sm font-semibold text-danger">Detection Error</p>
              <p className="mt-1 text-sm text-muted">{error}</p>
            </div>
          </div>
        </div>
      )}

      {/* Tips */}
      <div className="mt-4 rounded-xl border border-line bg-raised p-4">
        <div className="space-y-2 text-xs text-muted">
          <div className="flex items-start gap-2">
            <Zap size={14} className="shrink-0 text-botanical mt-0.5" />
            <p><span className="font-semibold text-ink">Tip:</span> Good lighting improves accuracy</p>
          </div>
          <div className="flex items-start gap-2">
            <Camera size={14} className="shrink-0 text-botanical mt-0.5" />
            <p><span className="font-semibold text-ink">Note:</span> First detection may take 30-60 seconds (server wake-up)</p>
          </div>
        </div>
      </div>
    </div>
  );
};

export default LiveDetection;
