"use client";

import AgentControls from "@/components/AgentControls";
import KnowledgeGraph from "@/components/KnowledgeGraph";

export default function Dashboard() {
    return (
        <main className="h-screen w-screen bg-void text-white flex flex-col overflow-hidden">
            {/* Header */}
            <header className="h-16 border-b border-white/10 flex items-center px-6 justify-between bg-black/50 backdrop-blur-md z-10">
                <div className="flex items-center gap-2">
                    <div className="w-3 h-3 bg-gold rounded-full animate-pulse" />
                    <h1 className="font-display font-bold text-xl tracking-widest">GEMLAN <span className="text-gold">OS</span></h1>
                </div>
                <div className="text-xs font-mono text-gray-500">CONNECTED: LOCALHOST:8000</div>
            </header>

            {/* Main Content */}
            <div className="flex-1 flex p-4 gap-4 overflow-hidden">
                {/* Sidebar Controls */}
                <aside className="w-80 flex flex-col gap-4">
                    <AgentControls />

                    {/* Mock Console Output */}
                    <div className="flex-1 bg-black border border-white/10 rounded-xl p-4 font-mono text-xs text-green-500 overflow-y-auto opacity-70">
                        <div> system ready...</div>
                        <div> &gt; knowledge engine online</div>
                        <div> &gt; waiting for instructions...</div>
                    </div>
                </aside>

                {/* Main Graph View */}
                <section className="flex-1 relative">
                    <KnowledgeGraph />

                    {/* Overlay Stats */}
                    <div className="absolute top-4 right-4 flex gap-4 pointer-events-none">
                        <div className="bg-black/80 backdrop-blur border border-white/20 px-4 py-2 rounded-lg">
                            <div className="text-[10px] text-gray-400 uppercase">Nodes</div>
                            <div className="text-xl font-display font-bold text-white">12</div>
                        </div>
                        <div className="bg-black/80 backdrop-blur border border-white/20 px-4 py-2 rounded-lg">
                            <div className="text-[10px] text-gray-400 uppercase">Edges</div>
                            <div className="text-xl font-display font-bold text-white">24</div>
                        </div>
                    </div>
                </section>
            </div>
        </main>
    );
}
