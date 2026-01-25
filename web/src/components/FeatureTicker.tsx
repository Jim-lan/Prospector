"use client";

import { ShieldCheck, Network, FileSearch, Cpu, Lock } from "lucide-react";
import { motion } from "framer-motion";

const features = [
    { icon: <FileSearch className="text-gold" />, title: "UNIVERSAL CONNECTORS", desc: "Logs, SQL, CSV, PDF" },
    { icon: <ShieldCheck className="text-signal" />, title: "AUTO GOVERNANCE", desc: "PII Masking & Compliance" },
    { icon: <Network className="text-purple-400" />, title: "DATA LINEAGE", desc: "Cross-Domain Tracking" },
    { icon: <Cpu className="text-red-400" />, title: "ZERO-COPY ENGINE", desc: "Compute-to-Data" },
    { icon: <Lock className="text-green-400" />, title: "AUDIT TRAILS", desc: "Immutable Ledger" },
];

export default function FeatureTicker() {
    return (
        <section className="border-y border-white/10 overflow-hidden py-12 relative backdrop-blur-sm">
            <div className="absolute inset-0 bg-grid-white/[0.02]" />

            <div className="flex gap-8 w-max animate-ticker">
                {/* Twice for infinite loop */}
                {[...features, ...features, ...features].map((f, i) => (
                    <div key={i} className="bg-white/5 border border-white/10 p-6 min-w-[300px] hover:bg-white/10 transition-colors group">
                        <div className="mb-4 p-3 bg-white/5 w-fit rounded-full group-hover:scale-110 transition-transform">{f.icon}</div>
                        <h3 className="font-display font-bold text-lg text-white mb-1 tracking-wide">{f.title}</h3>
                        <p className="font-body text-gray-400 text-sm">{f.desc}</p>
                    </div>
                ))}
            </div>

            {/* Ticker Animation Style */}
            <style jsx>{`
        @keyframes ticker {
          0% { transform: translateX(0); }
          100% { transform: translateX(-50%); }
        }
        .animate-ticker {
          animation: ticker 40s linear infinite;
        }
      `}</style>
        </section>
    );
}
