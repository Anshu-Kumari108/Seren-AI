"use client";

import { motion } from "framer-motion";
import { Card } from "@/components/ui/card";
import { Heart, Target, Sparkles, Wind, TrendingUp} from "lucide-react";

const missions = [
  {
    icon: <Heart className="w-8 h-8 text-primary" />,
    title: "A Space to Express Yourself",
    description:
      "Share your thoughts openly in a supportive, judgment-free space.",
  },
  {
    icon: <Target className="w-8 h-8 text-primary" />,
    title: "Build Self-Awareness",
    description:
      "Take time to reflect on your emotions, thoughts, and everyday experiences.",
  },
  {
    icon: <Wind className="w-8 h-8 text-primary" />,
    title: "Find Moments of Calm",
    description:
      "Explore simple ways to relax, pause, and manage everyday challenges.",
  },
  {
    icon: <TrendingUp className="w-8 h-8 text-primary" />,
    title: "Take Small Steps Forward",
    description:
      "Develop positive wellness habits at your own pace, one day at a time."
  },
  {
    icon: <Sparkles className="w-8 h-8 text-primary" />,
    title: "Our Values",
    description:
      "Privacy, Innovation, Empathy, and Trust form the cornerstone of our platform, ensuring the highest standards of care and security.",
  },
];

export default function AboutPage() {
  return (
    <div className="container mx-auto px-4 py-24">
      {/* Hero Section */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5 }}
        className="text-center mb-20"
      >
        <h1 className="text-4xl font-bold mb-6 bg-gradient-to-r from-primary to-primary/80 bg-clip-text text-transparent">
          About Seren AI
        </h1>
        <p className="text-xl text-muted-foreground max-w-3xl mx-auto">
          Small moments of reflection and self-care can help you build a healthier relationship with your emotions.
        </p>
      </motion.div>

      {/* Mission Cards */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-8 mb-20">
        {missions.map((mission, index) => (
          <motion.div
            key={mission.title}
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.5, delay: index * 0.1 }}
          >
            <Card className="p-6 text-center h-full bg-card/50 backdrop-blur supports-[backdrop-filter]:bg-background/60">
              <div className="mb-4 flex justify-center">{mission.icon}</div>
              <h3 className="text-xl font-semibold mb-3">{mission.title}</h3>
              <p className="text-muted-foreground">{mission.description}</p>
            </Card>
          </motion.div>
        ))}
      </div>
    </div>
  );
}