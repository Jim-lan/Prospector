"use client";

import { useState } from "react";
import { Play, Loader2, Map, Search, FileText } from "lucide-react";

export default function AgentControls() {
    const [target, setTarget] = useState("/Users/jinglan/ai_projects/Prospector/knowledge.db"); // Default for demo
    const [scanning, setScanning] = useState<string | null>(null);

    const runSkill = async (skill: string) => {
        setScanning(skill);
        try {
            await fetch("http://localhost:8000/api/agent/scan", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ skill_name: skill, target: target }),
            });
            // In a real app, we'd wait for a socket event, but here we just trigger it 
            // and let the Graph polling pick up changes.
        } catch (e) {
            console.error(e);
            alert("Failed to start scan");
        } finally {
            setTimeout(() => setScanning(null), 2000); // Fake cooldown
        }
    };

    const skills = [
        { id: "lantern", name: "Lantern", icon: <Search className="w-4 h-4" /> },
        { id: "cartographer", name: "Cartographer", icon: <Map className="w-4 h-4" /> },
        { id: "sifter", name: "Sifter", icon: <FileText className="w-4 h-4" /> },
    ];

    return (
        <div className="bg-glass p-4 rounded-xl border border-white/10">
            <h3 className="text-sm font-display font-bold text-gray-400 mb-4 uppercase tracking-widest">Agent Console</h3>

            <div className="mb-4">
                <label className="text-xs text-gray-500 block mb-1">TARGET RESOURCE</label>
                <input
                    type="text"
                    value={target}
                    onChange={(e) => setTarget(e.target.value)}
                    className="w-full bg-black/50 border border-white/20 rounded px-3 py-2 text-sm text-white focus:border-gold outline-none font-mono"
                />
            </div>

            <div className="flex gap-2">
                {skills.map((skill) => (
                    <button
                        key={skill.id}
                        onClick={() => runSkill(skill.id)}
                        disabled={!!scanning}
                        className={`flex-1 flex flex-col items-center justify-center gap-2 p-4 rounded-lg border transition-all
              ${scanning === skill.id
                                ? "bg-gold/20 border-gold text-gold animate-pulse"
                                : "bg-white/5 border-white/10 hover:bg-white/10 text-gray-300 hover:text-white"
                            }`}
                    >
                        {scanning === skill.id ? <Loader2 className="w-5 h-5 animate-spin" /> : skill.icon}
                        <span className="text-xs font-bold">{skill.name}</span>
                    </button>
                ))}
            </div>
        </div>
    );
}
