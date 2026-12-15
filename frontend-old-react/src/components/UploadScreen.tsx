import React, { useRef, useState } from 'react';
import { ArrowRight, Camera, Check, ImagePlus, LoaderCircle, Upload, X } from 'lucide-react';
import { formatFileSize } from '../utils/format';

interface UploadScreenProps {
  onImageUpload: (file: File) => void;
  loading: boolean;
}

const UploadScreen: React.FC<UploadScreenProps> = ({ onImageUpload, loading }) => {
  const [dragActive, setDragActive] = useState(false);
  const [preview, setPreview] = useState<string | null>(null);
  const [selectedFile, setSelectedFile] = useState<File | null>(null);
  const [validationError, setValidationError] = useState<string | null>(null);
  const [showCamera, setShowCamera] = useState(false);
  const [stream, setStream] = useState<MediaStream | null>(null);
  const fileInputRef = useRef<HTMLInputElement>(null);
  const videoRef = useRef<HTMLVideoElement>(null);
  const canvasRef = useRef<HTMLCanvasElement>(null);

  const handleFile = (file: File) => {
    setValidationError(null);
    if (!file.type.startsWith('image/')) {
      setValidationError('Choose an image file, such as JPEG, PNG, or WebP.');
      return;
    }
    if (file.size > 10 * 1024 * 1024) {
      setValidationError('This image is larger than 10 MB. Choose a smaller file.');
      return;
    }

    setSelectedFile(file);
    const reader = new FileReader();
    reader.onloadend = () => setPreview(reader.result as string);
    reader.readAsDataURL(file);
  };

  const handleDrop = (event: React.DragEvent) => {
    event.preventDefault();
    setDragActive(false);
    if (event.dataTransfer.files[0]) handleFile(event.dataTransfer.files[0]);
  };

  const resetImage = () => {
    setSelectedFile(null);
    setPreview(null);
    setValidationError(null);
    if (fileInputRef.current) fileInputRef.current.value = '';
  };

  const startCamera = async () => {
    try {
      const mediaStream = await navigator.mediaDevices.getUserMedia({ 
        video: { 
          facingMode: 'environment', // Use back camera on mobile
          width: { ideal: 1920 },
          height: { ideal: 1080 }
        } 
      });
      setStream(mediaStream);
      setShowCamera(true);
      setValidationError(null);
      
      // Wait for video element to be ready
      setTimeout(() => {
        if (videoRef.current) {
          videoRef.current.srcObject = mediaStream;
        }
      }, 100);
    } catch (error) {
      console.error('Camera access denied:', error);
      setValidationError('Camera access denied. Please allow camera permission or use upload instead.');
    }
  };

  const stopCamera = () => {
    if (stream) {
      stream.getTracks().forEach(track => track.stop());
      setStream(null);
    }
    setShowCamera(false);
  };

  const capturePhoto = () => {
    if (videoRef.current && canvasRef.current) {
      const video = videoRef.current;
      const canvas = canvasRef.current;
      
      // Set canvas size to match video
      canvas.width = video.videoWidth;
      canvas.height = video.videoHeight;
      
      // Draw video frame to canvas
      const ctx = canvas.getContext('2d');
      if (ctx) {
        ctx.drawImage(video, 0, 0);
        
        // Convert canvas to blob
        canvas.toBlob((blob) => {
          if (blob) {
            const file = new File([blob], `camera-capture-${Date.now()}.jpg`, { type: 'image/jpeg' });
            handleFile(file);
            stopCamera();
          }
        }, 'image/jpeg', 0.9);
      }
    }
  };

  // Cleanup camera on unmount
  React.useEffect(() => {
    return () => {
      if (stream) {
        stream.getTracks().forEach(track => track.stop());
      }
    };
  }, [stream]);

  if (loading) {
    return (
      <section className="mx-auto max-w-xl py-20 text-center" aria-live="polite" aria-busy="true">
        <div className="mx-auto flex h-14 w-14 items-center justify-center rounded-full bg-sage text-botanical">
          <LoaderCircle aria-hidden="true" size={25} className="animate-spin" />
        </div>
        <h1 className="mt-6 text-2xl font-semibold tracking-tight">Analyzing your image</h1>
        <p className="mt-2 text-sm leading-6 text-muted">This usually takes a few moments. Your result will appear here.</p>
        <div className="mx-auto mt-7 h-1 w-48 overflow-hidden rounded-full bg-line">
          <div className="h-full w-1/3 animate-pulse rounded-full bg-botanical" />
        </div>
      </section>
    );
  }

  return (
    <section className="mx-auto max-w-content py-5 sm:py-8">
      <div className="mb-8 flex flex-col justify-between gap-4 sm:mb-10 sm:flex-row sm:items-end">
        <div>
          <p className="text-xs font-semibold uppercase tracking-[0.14em] text-muted">Food scanner</p>
          <h1 className="mt-3 max-w-xl text-3xl font-semibold leading-tight tracking-[-0.04em] text-ink sm:text-5xl">Know what’s on your plate.</h1>
        </div>
        <p className="max-w-sm text-sm leading-6 text-muted">Add a photo to get a food identification and an estimated nutrition breakdown.</p>
      </div>

      <div className="grid gap-6 lg:grid-cols-[minmax(0,1fr)_18rem] lg:gap-8">
        <div className="min-w-0 rounded-[1.5rem] border border-white/10 bg-white/[0.025] p-4 shadow-subtle backdrop-blur-md sm:p-6">
          {preview && selectedFile ? (
            <div>
              <div className="relative overflow-hidden rounded-[1.25rem] bg-black/30">
                <img src={preview} alt={`Selected food: ${selectedFile.name}`} className="image-reveal max-h-[30rem] min-h-64 w-full object-contain" />
                <button type="button" onClick={resetImage} aria-label="Remove selected image" className="absolute right-3 top-3 flex h-10 w-10 items-center justify-center rounded-full bg-ink/75 text-white transition-colors hover:bg-ink">
                  <X aria-hidden="true" size={18} />
                </button>
              </div>
              <div className="mt-4 flex flex-col justify-between gap-4 sm:flex-row sm:items-center">
                <div className="min-w-0">
                  <p className="truncate text-sm font-medium text-ink">{selectedFile.name}</p>
                  <p className="mt-1 text-xs text-muted">{formatFileSize(selectedFile.size)}</p>
                </div>
                <button type="button" onClick={() => onImageUpload(selectedFile)} className="inline-flex min-h-12 items-center justify-center gap-2 rounded-full bg-[#F4F4F5] px-5 text-sm font-semibold text-[#09090B] transition-colors hover:bg-[#D4D4D8]">
                  Analyze meal <ArrowRight aria-hidden="true" size={16} />
                </button>
              </div>
            </div>
          ) : (
            <>
              {showCamera ? (
                <div className="relative overflow-hidden rounded-[1.25rem] bg-black/30">
                  <video 
                    ref={videoRef} 
                    autoPlay 
                    playsInline
                    className="max-h-[30rem] min-h-64 w-full object-cover"
                  />
                  <canvas ref={canvasRef} className="hidden" />
                  
                  <div className="absolute bottom-0 left-0 right-0 bg-gradient-to-t from-ink/80 to-transparent p-6">
                    <div className="flex items-center justify-center gap-4">
                      <button
                        type="button"
                        onClick={stopCamera}
                        className="inline-flex h-12 items-center justify-center gap-2 rounded-xl bg-white/90 px-5 text-sm font-semibold text-ink transition-colors hover:bg-white"
                      >
                        <X size={16} /> Cancel
                      </button>
                      <button
                        type="button"
                        onClick={capturePhoto}
                        className="inline-flex h-14 w-14 items-center justify-center rounded-full bg-botanical text-white transition-transform hover:scale-105 active:scale-95"
                        aria-label="Take photo"
                      >
                        <Camera size={24} />
                      </button>
                    </div>
                  </div>
                </div>
              ) : (
                <div
                  role="button"
                  tabIndex={0}
                  aria-label="Choose a food photo or drop one here"
                  onClick={() => fileInputRef.current?.click()}
                  onKeyDown={(event) => {
                    if (event.target === event.currentTarget && (event.key === 'Enter' || event.key === ' ')) {
                      event.preventDefault();
                      fileInputRef.current?.click();
                    }
                  }}
                  onDragEnter={(event) => { event.preventDefault(); setDragActive(true); }}
                  onDragOver={(event) => { event.preventDefault(); setDragActive(true); }}
                  onDragLeave={(event) => { event.preventDefault(); setDragActive(false); }}
                  onDrop={handleDrop}
                  className={`flex min-h-[22rem] cursor-pointer flex-col items-center justify-center rounded-xl border border-dashed px-5 py-10 text-center transition-colors focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-botanical sm:min-h-[27rem] ${dragActive ? 'border-botanical bg-sage/50' : 'border-line bg-raised hover:border-botanical'}`}
                >
                  <input ref={fileInputRef} type="file" accept="image/*" onChange={(event) => { if (event.target.files?.[0]) handleFile(event.target.files[0]); }} className="sr-only" id="food-image" aria-describedby={validationError ? 'image-error' : 'image-help'} />
                  <span className="flex h-14 w-14 items-center justify-center rounded-2xl bg-surface text-botanical shadow-sm">
                    <ImagePlus aria-hidden="true" size={25} strokeWidth={1.7} />
                  </span>
                  <h2 className="mt-5 text-lg font-semibold tracking-tight text-ink">Start with a photo of your meal</h2>
                  <p id="image-help" className="mt-2 max-w-sm text-sm leading-6 text-muted">Drag an image here or choose one from your device. Keep the food visible and well lit.</p>
                  
                  <div className="mt-6 flex flex-col gap-3 sm:flex-row">
                    <button
                      type="button"
                      onClick={(e) => {
                        e.stopPropagation();
                        fileInputRef.current?.click();
                      }}
                      className="inline-flex min-h-11 items-center justify-center gap-2 rounded-full bg-[#F4F4F5] px-5 text-sm font-semibold text-[#09090B] transition-colors hover:bg-[#D4D4D8]"
                    >
                      <Upload size={16} /> Upload photo
                    </button>
                    <button
                      type="button"
                      onClick={(e) => {
                        e.stopPropagation();
                        startCamera();
                      }}
                      className="inline-flex min-h-11 items-center justify-center gap-2 rounded-full border border-white/10 bg-white/[0.04] px-5 text-sm font-semibold text-ink transition-colors hover:bg-raised"
                    >
                      <Camera size={16} /> Take photo
                    </button>
                  </div>
                  
                  <p className="mt-4 text-xs text-muted">JPEG, PNG or WebP · up to 10 MB</p>
                  {validationError && <p id="image-error" role="alert" className="mt-4 text-sm font-medium text-danger">{validationError}</p>}
                </div>
              )}
            </>
          )}
        </div>

        <aside className="rounded-[1.5rem] border border-white/10 bg-white/[0.025] p-5 backdrop-blur-md sm:p-6">
          <p className="text-xs font-semibold uppercase tracking-[0.12em] text-botanical">For a clearer estimate</p>
          <ul className="mt-5 space-y-4">
            {['Use good, even lighting', 'Keep the food in focus', 'Photograph one meal at a time'].map((tip) => (
              <li key={tip} className="flex gap-3 text-sm leading-5 text-ink">
                <Check aria-hidden="true" size={17} className="mt-0.5 shrink-0 text-botanical" />{tip}
              </li>
            ))}
          </ul>
          <div className="mt-6 border-t border-line pt-5">
            <p className="text-xs leading-5 text-muted">Nutrition and portion values are estimates. Actual amounts vary with ingredients and preparation.</p>
          </div>
        </aside>
      </div>
    </section>
  );
};

export default UploadScreen;
