import type { Metadata } from "next";
// import { Rajdhani, Sora } from "next/font/google"; // Disabled due to network error
import "./globals.css";

// const rajdhani = Rajdhani({
//     subsets: ["latin"],
//     weight: ["300", "400", "500", "600", "700"],
//     variable: "--font-rajdhani"
// });

// const sora = Sora({
//     subsets: ["latin"],
//     weight: ["300", "400", "500", "600"],
//     variable: "--font-sora"
// });

export const metadata: Metadata = {
    title: "GEMLAN TECH | Enterprise Intelligence",
    description: "Illuminate Dark Data. Autonomous Mining Agent.",
};

export default function RootLayout({
    children,
}: Readonly<{
    children: React.ReactNode;
}>) {
    return (
        <html lang="en">
            {/* Removed font variables temporarily */}
            <body className={`font-body bg-black text-white`}>{children}</body>
        </html>
    );
}
