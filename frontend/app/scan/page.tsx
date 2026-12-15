'use client'

import { useState } from 'react'
import { useRouter } from 'next/navigation'
import Link from 'next/link'
import { ArrowLeft, Upload, Loader2, AlertCircle } from 'lucide-react'
import { predictFood } from '@/lib/api'

export default function ScanPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [preview, setPreview] = useState<string | null>(null)
  const [selectedFile, setSelectedFile] = useState<File | null>(null)

  const handleFileSelect = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0]
    if (!file) return

    // Validate file type
    if (!file.type.startsWith('image/')) {
      setError('Please select an image file')
      return
    }

    // Validate file size (max 10MB)
    if (file.size > 10 * 1024 * 1024) {
      setError('Image size must be less than 10MB')
      return
    }

    setSelectedFile(file)
    setPreview(URL.createObjectURL(file))
    setError(null)
  }

  const handleUpload = async () => {
    if (!selectedFile) return

    setLoading(true)
    setError(null)

    try {
      const result = await predictFood(selectedFile)
      
      // Store result in sessionStorage for results page
      sessionStorage.setItem('predictionResult', JSON.stringify(result))
      
      // Navigate to results
      router.push('/results')
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to analyze food')
      console.error('Upload error:', err)
    } finally {
      setLoading(false)
    }
  }

  const handleDrop = (e: React.DragEvent) => {
    e.preventDefault()
    const file = e.dataTransfer.files[0]
    if (file && file.type.startsWith('image/')) {
      setSelectedFile(file)
      setPreview(URL.createObjectURL(file))
      setError(null)
    }
  }

  const handleDragOver = (e: React.DragEvent) => {
    e.preventDefault()
  }

  return (
    <div className="min-h-screen bg-canvas">
      {/* Header */}
      <header className="border-b border-white/10 backdrop-blur-md">
        <div className="mx-auto max-w-7xl px-4 py-6 sm:px-6 lg:px-8">
          <div className="flex items-center gap-4">
            <Link 
              href="/"
              className="inline-flex items-center gap-2 text-sm text-muted hover:text-ink"
            >
              <ArrowLeft size={18} />
              Back
            </Link>
            <h1 className="text-2xl font-bold">Scan Food</h1>
          </div>
        </div>
      </header>

      <main className="mx-auto max-w-4xl px-4 py-12 sm:px-6 lg:px-8">
        {error && (
          <div role="alert" className="mb-6 flex gap-3 rounded-2xl border border-danger/30 bg-[#271719] p-4 text-danger">
            <AlertCircle size={18} className="mt-0.5 shrink-0" />
            <div>
              <p className="font-semibold">Error</p>
              <p className="mt-1 text-sm">{error}</p>
            </div>
          </div>
        )}

        <div className="space-y-6">
          {/* Upload Area */}
          <div
            onDrop={handleDrop}
            onDragOver={handleDragOver}
            className="group relative overflow-hidden rounded-3xl border-2 border-dashed border-white/20 bg-white/[0.02] p-12 text-center transition-all hover:border-botanical/50 hover:bg-white/[0.05]"
          >
            <input
              type="file"
              accept="image/*"
              onChange={handleFileSelect}
              className="absolute inset-0 cursor-pointer opacity-0"
              disabled={loading}
            />

            {preview ? (
              <div className="space-y-4">
                <img
                  src={preview}
                  alt="Preview"
                  className="mx-auto max-h-96 rounded-2xl object-contain"
                />
                <p className="text-sm text-muted">
                  {selectedFile?.name}
                </p>
              </div>
            ) : (
              <div className="space-y-4">
                <div className="inline-flex rounded-2xl bg-botanical/10 p-6">
                  <Upload size={48} className="text-botanical" />
                </div>
                <div>
                  <p className="text-lg font-semibold">Upload Food Photo</p>
                  <p className="mt-2 text-sm text-muted">
                    Drag and drop or click to browse
                  </p>
                  <p className="mt-1 text-xs text-muted">
                    Supports JPG, PNG (max 10MB)
                  </p>
                </div>
              </div>
            )}
          </div>

          {/* Action Buttons */}
          {selectedFile && (
            <div className="flex gap-4">
              <button
                onClick={() => {
                  setSelectedFile(null)
                  setPreview(null)
                  setError(null)
                }}
                className="flex-1 rounded-2xl border border-white/10 bg-white/[0.02] px-6 py-4 font-semibold transition-all hover:bg-white/[0.05]"
                disabled={loading}
              >
                Clear
              </button>
              <button
                onClick={handleUpload}
                disabled={loading}
                className="flex-1 rounded-2xl bg-botanical px-6 py-4 font-semibold text-canvas transition-all hover:bg-botanical/90 disabled:opacity-50"
              >
                {loading ? (
                  <span className="flex items-center justify-center gap-2">
                    <Loader2 size={18} className="animate-spin" />
                    Analyzing...
                  </span>
                ) : (
                  'Analyze Food'
                )}
              </button>
            </div>
          )}

          {/* Info Cards */}
          <div className="grid gap-4 sm:grid-cols-3">
            <InfoCard
              title="Fast Analysis"
              description="Get results in 2-3 seconds"
            />
            <InfoCard
              title="104 Foods"
              description="Trained on diverse categories"
            />
            <InfoCard
              title="High Accuracy"
              description="State-of-the-art AI model"
            />
          </div>
        </div>
      </main>
    </div>
  )
}

function InfoCard({ title, description }: { title: string; description: string }) {
  return (
    <div className="rounded-xl border border-white/10 bg-white/[0.02] p-4 text-center">
      <p className="font-semibold">{title}</p>
      <p className="mt-1 text-xs text-muted">{description}</p>
    </div>
  )
}
