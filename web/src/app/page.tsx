"use client";

import Hero from "@/components/Hero";
import FeatureGrid from "@/components/FeatureGrid";

export default function Home() {
    return (
        <main className="min-h-screen bg-slate-950 text-white selection:bg-gold selection:text-black">
            <Hero />
            <FeatureGrid />
        </main>
    );
}
