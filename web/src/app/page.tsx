import Hero from "@/components/Hero";
import FeatureTicker from "@/components/FeatureTicker";
import Features from "@/components/Features";
import HexGrid from "@/components/HexGrid";

export default function Home() {
    return (
        <main className="min-h-screen bg-void text-white selection:bg-gold selection:text-black relative">
            {/* Global Fixed Background */}
            <div className="fixed inset-0 z-0 bg-void">
                <div
                    className="absolute inset-0 bg-no-repeat bg-center"
                    style={{
                        backgroundImage: "url('/hero_final_v5.png')",
                        backgroundSize: 'cover',
                        backgroundPosition: 'center center'
                    }}
                />
                <div className="absolute inset-0 bg-black/0 backdrop-blur-[0px]" />
                <HexGrid />
                <div className="absolute inset-0 bg-gradient-to-b from-transparent via-transparent to-void/20" />
            </div>

            <div className="relative z-10">
                <Hero />
                <FeatureTicker />
                <Features />
            </div>
        </main>
    );
}
