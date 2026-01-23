import { ShieldCheck, Network, FileSearch } from "lucide-react";

const features = [
    {
        icon: <FileSearch className="w-8 h-8 text-gold" />,
        title: "Universal Connectors",
        desc: "Ingest System Logs, Product Docs, Contracts, and SQL Databases. We connect to it all."
    },
    {
        icon: <ShieldCheck className="w-8 h-8 text-blue-400" />,
        title: "Governance & Audit",
        desc: "Automatic PII Masking and Schema Drift detection. Generate compliance reports instantly."
    },
    {
        icon: <Network className="w-8 h-8 text-purple-400" />,
        title: "Linear Scalability",
        desc: "Start with one system. Expand to the entire corporation. We build the lineage automatically."
    }
];

export default function FeatureGrid() {
    return (
        <section className="py-24 bg-slate-900" id="features">
            <div className="container mx-auto px-6">
                <div className="grid md:grid-cols-3 gap-12">
                    {features.map((f, i) => (
                        <div key={i} className="bg-glass p-8 rounded-2xl hover:bg-white/5 transition-all">
                            <div className="mb-4">{f.icon}</div>
                            <h3 className="text-xl font-bold mb-2 text-white">{f.title}</h3>
                            <p className="text-slate-400">{f.desc}</p>
                        </div>
                    ))}
                </div>
            </div>
        </section>
    );
}
