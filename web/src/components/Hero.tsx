"use client";

import { motion } from "framer-motion";
import Link from "next/link";
import { ArrowRight, Hexagon } from "lucide-react";

export default function Hero() {
    return (
        <section className="relative h-screen w-full overflow-hidden flex items-center justify-center">
            {/* Background Image */}
            <div
                className="absolute inset-0 z-0 bg-cover bg-center"
                style={{ backgroundImage: "url('/hero.png')" }}
            >
                <div className="absolute inset-0 bg-black/50" /> {/* Overlay */}
            </div>

            {/* Content */}
            <div className="relative z-10 text-center max-w-4xl px-6">
                <motion.div
                    initial={{ opacity: 0, y: 20 }}
                    animate={{ opacity: 1, y: 0 }}
                    transition={{ duration: 0.8 }}
                >
                    <div className="flex justify-center mb-6">
                        <Hexagon className="w-16 h-16 text-gold animate-pulse" />
                    </div>
                    <h1 className="text-6xl md:text-8xl font-bold tracking-tighter mb-6">
                        GEMLAN <span className="text-gold text-glow">TECH</span>
                    </h1>
                    <p className="text-xl md:text-2xl text-gray-200 mb-8 font-light">
                        Illuminating Your Enterprise Intelligence.
                        <br />
                        <span className="text-sm opacity-70">From Dark Data to Golden Knowledge.</span>
                    </p>

                    <Link
                        href="/dashboard"
                        className="inline-flex items-center gap-2 px-8 py-4 bg-gold/10 hover:bg-gold/20 border border-gold text-gold rounded-full text-lg transition-all hover:scale-105 backdrop-blur-md"
                    >
                        Start Exploration <ArrowRight className="w-5 h-5" />
                    </Link>
                </motion.div>
            </div>

            {/* Scroll Indicator */}
            <div className="absolute bottom-10 animate-bounce">
                <span className="text-gray-400 text-sm tracking-widest">SCROLL TO DISCOVER</span>
            </div>
        </section>
    );
}
