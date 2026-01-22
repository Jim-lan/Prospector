"use client";

import { motion } from "framer-motion";
import { Hammer, Search, Filter, FileText } from "lucide-react";
import SkillsBox from "../components/SkillsBox";

export default function Home() {
    return (
        <main className="flex min-h-screen flex-col items-center justify-between p-24 overflow-x-hidden">

            {/* Hero Section */}
            <section className="relative w-full min-h-[80vh] flex flex-col items-center justify-center text-center">
                <motion.div
                    initial={{ opacity: 0, y: 50 }}
                    animate={{ opacity: 1, y: 0 }}
                    transition={{ duration: 0.8 }}
                    className="z-10"
                >
                    <h1 className="text-6xl md:text-8xl font-bold tracking-tighter mb-6">
                        Stop <span className="text-gray-500 line-through">Digging</span>.
                        <br />
                        Start <span className="text-mining-gold text-glow">Mining</span>.
                    </h1>
                    <p className="text-xl md:text-2xl text-gray-300 max-w-2xl mx-auto mb-10">
                        The Autonomous AI Agent that turns raw enterprise data into actionable gold.
                    </p>

                    <motion.button
                        whileHover={{ scale: 1.05 }}
                        whileTap={{ scale: 0.95 }}
                        className="px-8 py-4 bg-mining-gold text-black font-bold rounded-full text-lg shadow-[0_0_20px_rgba(255,215,0,0.5)]"
                    >
                        Enter the Mine
                    </motion.button>
                </motion.div>

                {/* Background Decorative Elements */}
                <div className="absolute inset-0 z-0 pointer-events-none">
                    <div className="absolute top-1/4 left-1/4 w-64 h-64 bg-mining-blue/10 rounded-full blur-[100px]" />
                    <div className="absolute bottom-1/4 right-1/4 w-96 h-96 bg-mining-gold/10 rounded-full blur-[100px]" />
                </div>
            </section>

            {/* Skills Box Section */}
            <section className="w-full py-20">
                <div className="max-w-6xl mx-auto">
                    <div className="text-center mb-16">
                        <h2 className="text-4xl font-bold mb-4">The Dynamic Skills Box</h2>
                        <p className="text-gray-400">Prospector equips the right tool for the terrain.</p>
                    </div>

                    <SkillsBox />
                </div>
            </section>

            {/* Footer */}
            <footer className="w-full py-10 border-t border-white/10 text-center text-gray-500">
                <p>© 2024 Project Prospector. Built with Antigravity.</p>
            </footer>
        </main>
    );
}
