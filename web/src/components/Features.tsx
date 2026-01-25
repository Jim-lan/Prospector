"use client";

// import { useRef } from "react";
// import { motion, useScroll, useTransform } from "framer-motion"; 
// Removed animation libraries as we switched to static layout
import {
    Network,
    ShieldCheck,
    Cpu,
    FileBox,
    Zap,
    Globe2
} from "lucide-react";

const features = [
    {
        icon: <Network className="w-8 h-8 text-gold" />,
        title: "Universal Connectors",
        description: "Ingest structured tables, PDF documents, and raw logs with zero friction. Our engine normalizes data streams instantly.",
    },
    {
        icon: <ShieldCheck className="w-8 h-8 text-signal" />,
        title: "Auto-Governance",
        description: "Built-in PII masking ensures compliance from day one. Detects sensitive data patterns and sanitizes in real-time.",
    },
    {
        icon: <Cpu className="w-8 h-8 text-purple-400" />,
        title: "Zero-Copy Engine",
        description: "Perform analytics without expensive data duplication. Compute moves to the data, reducing latency and storage costs.",
    },
    {
        icon: <FileBox className="w-8 h-8 text-red-400" />,
        title: "Immutable Ledger",
        description: "Every transaction and query is cryptographically signed. Full audit trails for maximum enterprise security.",
    },
    {
        icon: <Zap className="w-8 h-8 text-yellow-300" />,
        title: "Real-Time Intelligence",
        description: "Transform static reports into live dashboards. Watch your data pipeline evolve as new information flows in.",
    },
    {
        icon: <Globe2 className="w-8 h-8 text-blue-400" />,
        title: "Global Mesh",
        description: "Distributed architecture allows nodes to communicate across regions, forming a resilient data processing mesh.",
    },
];

const container = {
    hidden: { opacity: 0 },
    show: {
        opacity: 1,
        transition: {
            staggerChildren: 0.1
        }
    }
};

const item = {
    hidden: { opacity: 0, y: 20 },
    show: { opacity: 1, y: 0 }
};

export default function Features() {
    return (
        <section id="features" className="relative min-h-screen py-32 bg-transparent">
            <div className="max-w-7xl mx-auto px-6">
                {/* Header - Static */}
                <div className="text-center mb-24 max-w-4xl mx-auto p-12 rounded-3xl bg-white/5 border border-white/10 backdrop-blur-md">
                    <h2 className="text-4xl md:text-5xl font-display font-bold mb-6 tracking-wide">
                        ENTERPRISE-GRADE <span className="text-gold">CAPABILITIES</span>
                    </h2>
                    <p className="text-gray-400 text-lg font-light leading-relaxed max-w-3xl mx-auto">
                        Prospector isn't just a database. It's a sentient layer for your enterprise information architecture, designed to make the invisible visible.
                    </p>
                </div>

                {/* Features Grid - Static */}
                <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
                    {features.map((feature, idx) => (
                        <div
                            key={idx}
                            className="group relative p-8 transition-all duration-500 rounded-2xl bg-white/5 border border-white/10 hover:bg-white/10 backdrop-blur-sm"
                        >
                            <div className="relative z-10">
                                <div className="mb-6 p-4 bg-black/40 w-fit rounded-lg border border-white/5 group-hover:scale-110 transition-transform duration-300 group-hover:border-gold/20">
                                    {feature.icon}
                                </div>

                                <h3 className="text-3xl font-display font-bold mb-4 text-white group-hover:text-gold transition-colors">
                                    {feature.title}
                                </h3>

                                <p className="text-gray-300 text-lg leading-relaxed group-hover:text-white transition-colors">
                                    {feature.description}
                                </p>
                            </div>
                        </div>
                    ))}
                </div>
            </div>
        </section>
    );
}
