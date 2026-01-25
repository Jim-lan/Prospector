"use client";

import { motion } from "framer-motion";
import Link from "next/link";
import { ArrowRight } from "lucide-react";

export default function Hero() {
  return (
    <section className="relative min-h-screen w-full flex flex-col justify-end items-center pb-32 p-6">
      {/* Centered Content - Moved to bottom third */}
      <div className="relative z-10 w-full max-w-5xl flex flex-col items-center text-center">
        <motion.div
          initial={{ opacity: 0, scale: 0.95 }}
          animate={{ opacity: 1, scale: 1 }}
          transition={{ duration: 0.5, ease: "easeOut" }}
          className="bg-black/[0.02] border border-white/5 p-6 rounded-2xl shadow-2xl w-full max-w-2xl mx-auto mt-[15vh] flex flex-col items-center gap-6"
        >
          <div className="flex justify-center">
            <div className="px-6 py-2 rounded-full border border-gold/30 bg-black/20 backdrop-blur-md text-gold text-sm font-display tracking-[0.3em] uppercase shadow-lg">
              Financial Intelligence Hub
            </div>
          </div>

          {/* Text Container with subtle blur */}
          <div className="bg-black/30 backdrop-blur-sm p-6 rounded-xl border border-white/10 shadow-lg w-full max-w-xl">
            <h1 className="text-3xl md:text-5xl font-display font-bold leading-[0.9] tracking-tighter text-white text-center mb-4">
              ILLUMINATE<br />
              <span className="text-transparent bg-clip-text bg-gradient-to-r from-white via-gold to-white animate-text-shimmer bg-[length:200%_auto]">
                THE DARK DATA
              </span>
            </h1>

            <p className="text-lg md:text-xl font-body text-gray-200 leading-relaxed font-light text-center">
              Autonomous mining for the modern enterprise. Unlock hidden value in your unstructured data streams.
            </p>
          </div>

          <div className="flex flex-col md:flex-row items-center justify-center gap-4 w-full">
            <Link
              href="/dashboard"
              className="group relative px-8 py-4 bg-gold text-black font-display font-bold text-lg tracking-wide rounded-sm overflow-hidden transition-all hover:scale-105 shadow-gold/20 shadow-lg"
            >
              <div className="absolute inset-0 w-full h-full bg-white/40 translate-y-full group-hover:translate-y-0 transition-transform duration-300 ease-out" />
              <span className="relative flex items-center gap-2">
                INITIALIZE CONSOLE <ArrowRight className="w-4 h-4" />
              </span>
            </Link>

            <Link
              href="#features"
              className="group relative px-8 py-4 bg-gold text-black font-display font-bold text-lg tracking-wide rounded-sm overflow-hidden transition-all hover:scale-105 shadow-gold/20 shadow-lg"
            >
              <div className="absolute inset-0 w-full h-full bg-white/40 translate-y-full group-hover:translate-y-0 transition-transform duration-300 ease-out" />
              <span className="relative flex items-center gap-2">
                EXPLORE CAPABILITIES
              </span>
            </Link>
          </div>
        </motion.div>
      </div>
    </section>
  );
}
