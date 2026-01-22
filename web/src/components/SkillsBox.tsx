"use client";

import { useState } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { Flashlight, Hammer, Filter, FileText, ChevronRight } from "lucide-react";

type Skill = {
    id: string;
    name: string;
    icon: React.ElementType;
    description: string;
    color: string;
    action: string;
};

const skills: Skill[] = [
    {
        id: "lantern",
        name: "The Lantern",
        icon: Flashlight,
        description: "Metadata & Schema Discovery. Illuminating the dark corners of your data.",
        color: "text-yellow-200",
        action: "Shadow Mapping..."
    },
    {
        id: "pickaxe",
        name: "The Pickaxe",
        icon: Hammer,
        description: "Precision Extraction. Generating complex SQL/LogQL queries.",
        color: "text-gray-300",
        action: "Extracting Vein..."
    },
    {
        id: "pan",
        name: "The Pan",
        icon: Filter,
        description: "Sifting & Refining. Filtering noise to find the gold nuggets.",
        color: "text-amber-500",
        action: "Sifting Anomalies..."
    },
    {
        id: "assayer",
        name: "The Assayer",
        icon: FileText,
        description: "Value Report. Summarizing insights into actionable intelligence.",
        color: "text-blue-200",
        action: "Minting Report..."
    },
];

export default function SkillsBox() {
    const [activeSkill, setActiveSkill] = useState<Skill>(skills[0]);

    return (
        <div className="flex flex-col md:flex-row gap-8 items-stretch h-[500px]">

            {/* Skill Selector (Inventory) */}
            <div className="w-full md:w-1/3 flex flex-col gap-4">
                {skills.map((skill) => (
                    <motion.div
                        key={skill.id}
                        onClick={() => setActiveSkill(skill)}
                        className={`cursor-pointer p-4 rounded-xl border transition-all ${activeSkill.id === skill.id
                                ? "bg-white/10 border-mining-gold shadow-[0_0_15px_rgba(255,215,0,0.2)]"
                                : "bg-white/5 border-transparent hover:bg-white/10"
                            }`}
                        whileHover={{ scale: 1.02 }}
                        whileTap={{ scale: 0.98 }}
                    >
                        <div className="flex items-center gap-4">
                            <div className={`p-2 rounded-lg bg-black/50 ${skill.color}`}>
                                <skill.icon size={24} />
                            </div>
                            <div>
                                <h3 className="font-bold text-lg">{skill.name}</h3>
                            </div>
                            {activeSkill.id === skill.id && <ChevronRight className="ml-auto text-mining-gold" />}
                        </div>
                    </motion.div>
                ))}
            </div>

            {/* Active Skill Display (The Equip Slot) */}
            <div className="w-full md:w-2/3 glass-panel rounded-2xl p-8 relative overflow-hidden flex flex-col items-center justify-center text-center">
                <AnimatePresence mode="wait">
                    <motion.div
                        key={activeSkill.id}
                        initial={{ opacity: 0, scale: 0.8, rotate: -10 }}
                        animate={{ opacity: 1, scale: 1, rotate: 0 }}
                        exit={{ opacity: 0, scale: 1.2, rotate: 10 }}
                        transition={{ duration: 0.4 }}
                        className="flex flex-col items-center"
                    >
                        <div className={`p-8 rounded-full bg-gradient-to-br from-white/10 to-transparent border border-white/20 mb-6 ${activeSkill.color}`}>
                            <activeSkill.icon size={80} />
                        </div>

                        <h2 className="text-4xl font-bold mb-4">{activeSkill.name}</h2>
                        <p className="text-xl text-gray-300 max-w-md mb-8">{activeSkill.description}</p>

                        <div className="bg-black/40 px-6 py-2 rounded-full font-mono text-xs text-mining-gold border border-mining-gold/30 animate-pulse">
                            STATUS: {activeSkill.action}
                        </div>
                    </motion.div>
                </AnimatePresence>

                {/* Decorative background grid */}
                <div className="absolute inset-0 bg-[url('/grid.svg')] opacity-10 pointer-events-none" />
            </div>
        </div>
    );
}
