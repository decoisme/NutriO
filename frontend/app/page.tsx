'use client'

import Link from 'next/link'
import { motion } from 'framer-motion'
import { Scan, History, Zap, Shield, Brain, TrendingUp } from 'lucide-react'

export default function HomePage() {
  return (
    <div className="min-h-screen bg-gradient-to-b from-canvas via-canvas to-[#0a1a0f]">
      {/* Header */}
      <header className="border-b border-white/10 backdrop-blur-md">
        <div className="mx-auto max-w-7xl px-4 py-6 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between">
            <motion.h1 
              initial={{ opacity: 0, x: -20 }}
              animate={{ opacity: 1, x: 0 }}
              className="text-2xl font-bold text-botanical"
            >
              NutriO
            </motion.h1>
            <Link 
              href="/scan"
              className="rounded-full bg-botanical px-6 py-2.5 text-sm font-semibold text-canvas transition-all hover:bg-botanical/90"
            >
              Start Scanning
            </Link>
          </div>
        </div>
      </header>

      {/* Hero Section */}
      <section className="relative overflow-hidden px-4 py-20 sm:px-6 lg:px-8">
        <div className="mx-auto max-w-7xl">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.5 }}
            className="text-center"
          >
            <h2 className="text-5xl font-bold tracking-tight sm:text-7xl">
              Know What You
              <span className="block bg-gradient-to-r from-botanical to-emerald-400 bg-clip-text text-transparent">
                Eat Instantly
              </span>
            </h2>
            <p className="mx-auto mt-6 max-w-2xl text-lg text-muted">
              AI-powered food recognition and nutrition analysis. 
              Just snap a photo and get instant nutritional information with machine learning precision.
            </p>
            <div className="mt-10 flex items-center justify-center gap-4">
              <Link
                href="/scan"
                className="flex items-center gap-2 rounded-full bg-botanical px-8 py-4 text-base font-semibold text-canvas transition-all hover:bg-botanical/90 hover:scale-105"
              >
                <Scan size={20} />
                Scan Your Food
              </Link>
              <Link
                href="/history"
                className="flex items-center gap-2 rounded-full border border-white/10 bg-white/5 px-8 py-4 text-base font-semibold backdrop-blur-md transition-all hover:bg-white/10"
              >
                <History size={20} />
                View History
              </Link>
            </div>
          </motion.div>
        </div>

        {/* Background gradient effect */}
        <div className="absolute -top-40 left-1/2 -z-10 h-96 w-96 -translate-x-1/2 rounded-full bg-botanical/20 blur-[100px]" />
      </section>

      {/* Features Section */}
      <section className="px-4 py-20 sm:px-6 lg:px-8">
        <div className="mx-auto max-w-7xl">
          <motion.div
            initial={{ opacity: 0 }}
            whileInView={{ opacity: 1 }}
            viewport={{ once: true }}
            className="grid gap-8 md:grid-cols-2 lg:grid-cols-3"
          >
            <FeatureCard
              icon={<Brain size={24} />}
              title="AI-Powered Recognition"
              description="Advanced SegFormer neural network trained on 104 food categories for accurate identification."
            />
            <FeatureCard
              icon={<Zap size={24} />}
              title="Instant Analysis"
              description="Get nutrition information in seconds. Upload a photo and receive detailed macro breakdown instantly."
            />
            <FeatureCard
              icon={<Shield size={24} />}
              title="Accurate Portions"
              description="Estimate portion sizes with optional manual calibration for precision tracking."
            />
            <FeatureCard
              icon={<TrendingUp size={24} />}
              title="Track Progress"
              description="Save meals to your history and monitor your nutritional intake over time."
            />
            <FeatureCard
              icon={<History size={24} />}
              title="Meal History"
              description="Review past meals with timestamps, portions, and complete nutritional data."
            />
            <FeatureCard
              icon={<Scan size={24} />}
              title="Multi-Mode Detection"
              description="Upload photos or use live camera detection for flexible scanning options."
            />
          </motion.div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="px-4 py-20 sm:px-6 lg:px-8">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          className="mx-auto max-w-4xl rounded-3xl border border-white/10 bg-gradient-to-br from-botanical/10 to-emerald-900/10 p-12 text-center backdrop-blur-md"
        >
          <h3 className="text-3xl font-bold">Ready to Start Your Journey?</h3>
          <p className="mt-4 text-lg text-muted">
            Take control of your nutrition with AI-powered food analysis
          </p>
          <Link
            href="/scan"
            className="mt-8 inline-flex items-center gap-2 rounded-full bg-botanical px-10 py-4 text-base font-semibold text-canvas transition-all hover:bg-botanical/90 hover:scale-105"
          >
            <Scan size={20} />
            Start Scanning Now
          </Link>
        </motion.div>
      </section>

      {/* Footer */}
      <footer className="border-t border-white/10 px-4 py-8 text-center text-sm text-muted">
        <p className="font-medium text-ink">NutriO</p>
        <p className="mt-2 text-xs">Nutrition values are estimates and are not medical advice.</p>
      </footer>
    </div>
  )
}

function FeatureCard({ icon, title, description }: { icon: React.ReactNode; title: string; description: string }) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      whileInView={{ opacity: 1, y: 0 }}
      viewport={{ once: true }}
      transition={{ duration: 0.5 }}
      className="group rounded-2xl border border-white/10 bg-white/[0.02] p-6 backdrop-blur-md transition-all hover:border-botanical/30 hover:bg-white/[0.05]"
    >
      <div className="inline-flex rounded-xl bg-botanical/10 p-3 text-botanical transition-all group-hover:bg-botanical/20">
        {icon}
      </div>
      <h3 className="mt-4 text-xl font-semibold">{title}</h3>
      <p className="mt-2 text-sm text-muted">{description}</p>
    </motion.div>
  )
}
