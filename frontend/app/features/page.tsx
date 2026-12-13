"use client";

import { motion } from "framer-motion";
import { Card } from "@/components/ui/card";
import {
  Brain,
  Shield,
  Fingerprint,
  Activity,
  Bot,
  LineChart,
  Wifi,
  Heart,
} from "lucide-react";

const features = [
  {
    icon: <Bot className="w-10 h-10 text-primary" />,
    title: "AI-Powered Wellness Companion",
    description:
      "Interact with an AI-powered companion that provides supportive conversations and guidance to help you navigate everyday emotional challenges.",
  },
  {
    icon: <Heart className="w-10 h-10 text-primary" />,
    title: "Personalized Support",
    description:
      "Receive responses tailored to your concerns, feelings, and conversation context, making every interaction more relevant to your needs.",
  },
  {
    icon: <Brain className="w-10 h-10 text-primary" />,
    title: "Emotion Analysis",
    description:
      "Understand emotional patterns through AI-based analysis of conversations, helping identify feelings such as stress, anxiety, and sadness.",
  },
  {
    icon: <Activity className="w-10 h-10 text-primary" />,
    title: "Wellness Activity Suggestions",
    description:
      "Get helpful activity suggestions, including breathing exercises and relaxation techniques, based on what you share during conversations.",
  },
  {
    icon: <LineChart className="w-10 h-10 text-primary" />,
    title: "Chat History Management",
    description:
      "Access previous conversations and manage multiple chat sessions, making it easier to continue your wellness journey.",
  },
  {
    icon: <Brain className="w-10 h-10 text-primary" />,
    title: "Context-Aware Conversations",
    description:
      "Experience meaningful conversations where the AI uses the context of your messages to generate relevant and coherent responses.",
  },
  {
    icon: <Shield className="w-10 h-10 text-primary" />,
    title: "Secure User Authentication",
    description:
      "Sign in to your personal account and access your own chat sessions through authenticated application access.",
  },
  {
    icon: <Heart className="w-10 h-10 text-primary" />,
    title: "Everyday Mental Wellness",
    description:
      "Use Seren AI as a supportive space to express your thoughts, reflect on your emotions, and explore healthy wellness practices.",
  },
];

export default function FeaturesPage() {
  return (
    <div className="container mx-auto px-4 py-24">
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5 }}
        className="text-center mb-16"
      >
        <h1 className="text-4xl font-bold mb-6 bg-gradient-to-r from-primary to-primary/80 bg-clip-text text-transparent">
          Platform Features
        </h1>
        <p className="text-xl text-muted-foreground max-w-2xl mx-auto">
          Discover Seren AI, your AI-powered mental wellness companion, designed
          to provide personalized support, meaningful conversations, and helpful
          wellness activities whenever you need them.
        </p>
      </motion.div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
        {features.map((feature, index) => (
          <motion.div
            key={feature.title}
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.5, delay: index * 0.1 }}
          >
            <Card className="p-6 h-full hover:shadow-lg transition-shadow duration-300 bg-card/50 backdrop-blur supports-[backdrop-filter]:bg-background/60">
              <div className="mb-4">{feature.icon}</div>
              <h3 className="text-xl font-semibold mb-2">{feature.title}</h3>
              <p className="text-muted-foreground">{feature.description}</p>
            </Card>
          </motion.div>
        ))}
      </div>

      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5, delay: 0.8 }}
        className="text-center mt-16"
      >
        <h2 className="text-2xl font-semibold mb-4">Ready to Get Started?</h2>
        <p className="text-muted-foreground mb-8">
          Take a moment for yourself, explore your thoughts, and make your
          mental well-being a priority with Seren AI.
        </p>
        <a
          href="/dashboard"
          className="inline-flex items-center px-6 py-3 rounded-lg bg-primary text-primary-foreground hover:bg-primary/90 transition-colors"
        >
          Start Your Journey
          <Heart className="ml-2 w-5 h-5" />
        </a>
      </motion.div>
    </div>
  );
}
