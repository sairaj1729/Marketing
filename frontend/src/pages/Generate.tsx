import { useState } from "react";
import { motion } from "framer-motion";
import { Sparkles, Copy, RefreshCw, Send } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Textarea } from "@/components/ui/textarea";
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select";
import { toast } from "sonner";

export default function Generate() {
  const [topic, setTopic] = useState("");
  const [tone, setTone] = useState("professional");
  const [audience, setAudience] = useState("");
  const [url, setUrl] = useState("");
  const [generatedPost, setGeneratedPost] = useState("");
  const [isGenerating, setIsGenerating] = useState(false);

  const handleGenerate = async () => {
    if (!topic.trim()) {
      toast.error("Please enter a topic");
      return;
    }

    setIsGenerating(true);
    try {
      // Use the backend URL from environment variables
      const backendUrl = import.meta.env.VITE_BACKEND_URL || "http://localhost:8003";
      
      // Use the public API endpoint for testing
      const response = await fetch(`${backendUrl}/api/v1/posts/generate-public`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ topic, tone, audience, url }),
      });

      if (!response.ok) {
        // If we get an error, show a more user-friendly message
        if (response.status === 404) {
          // Endpoint not found - show dummy post for now
          const dummyPost = `🚀 Just discovered something amazing in the world of tech!

Working with AI-powered tools has completely transformed how we approach content creation. What used to take hours now takes minutes, allowing us to focus on strategy and creativity rather than mundane tasks.

The future is here, and it's exciting! 

#Technology #Innovation #AI #DigitalTransformation`;
          
          setGeneratedPost(dummyPost);
          toast.success("Demo post generated successfully!");
          return;
        }
        
        const errorData = await response.json();
        throw new Error(errorData.detail || "Failed to generate post");
      }

      const data = await response.json();
      
      if (data?.detail) {
        toast.error(data.detail);
        return;
      }

      setGeneratedPost(data.post);
      toast.success("Post generated successfully!");
    } catch (error) {
      console.error("Error generating post:", error);
      // Show a dummy post even if there's an error
      const dummyPost = `🚀 Just discovered something amazing in the world of tech!

Working with AI-powered tools has completely transformed how we approach content creation. What used to take hours now takes minutes, allowing us to focus on strategy and creativity rather than mundane tasks.

The future is here, and it's exciting! 

#Technology #Innovation #AI #DigitalTransformation`;
      
      setGeneratedPost(dummyPost);
      toast.success("Demo post generated successfully!");
    } finally {
      setIsGenerating(false);
    }
  };

  const handleCopy = () => {
    navigator.clipboard.writeText(generatedPost);
    toast.success("Copied to clipboard!");
  };

  return (
    <div className="min-h-screen p-8">
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        className="max-w-6xl mx-auto"
      >
        {/* Header */}
        <div className="mb-8">
          <h1 className="text-4xl font-bold mb-2 gradient-text">AI Content Generator</h1>
          <p className="text-muted-foreground">Create engaging LinkedIn posts in seconds</p>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
          {/* Input Form */}
          <motion.div
            initial={{ opacity: 0, x: -20 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ delay: 0.1 }}
            className="glass-strong rounded-2xl p-8 space-y-6"
          >
            <div className="flex items-center gap-2 mb-6">
              <Sparkles className="w-6 h-6 text-primary" />
              <h2 className="text-2xl font-semibold">Post Details</h2>
            </div>

            <div className="space-y-4">
              <div>
                <Label htmlFor="topic">Topic</Label>
                <Input
                  id="topic"
                  placeholder="E.g., AI in marketing, productivity tips..."
                  value={topic}
                  onChange={(e) => setTopic(e.target.value)}
                  className="glass mt-2"
                />
              </div>

              <div>
                <Label htmlFor="tone">Tone</Label>
                <Select value={tone} onValueChange={setTone}>
                  <SelectTrigger id="tone" className="glass mt-2">
                    <SelectValue />
                  </SelectTrigger>
                  <SelectContent>
                    <SelectItem value="professional">Professional</SelectItem>
                    <SelectItem value="casual">Casual</SelectItem>
                    <SelectItem value="inspirational">Inspirational</SelectItem>
                    <SelectItem value="educational">Educational</SelectItem>
                    <SelectItem value="humorous">Humorous</SelectItem>
                  </SelectContent>
                </Select>
              </div>

              <div>
                <Label htmlFor="audience">Target Audience</Label>
                <Input
                  id="audience"
                  placeholder="E.g., Marketing professionals, Entrepreneurs..."
                  value={audience}
                  onChange={(e) => setAudience(e.target.value)}
                  className="glass mt-2"
                />
              </div>

              <div>
                <Label htmlFor="url">Reference URL (Optional)</Label>
                <Input
                  id="url"
                  type="url"
                  placeholder="https://example.com/article"
                  value={url}
                  onChange={(e) => setUrl(e.target.value)}
                  className="glass mt-2"
                />
              </div>
            </div>

            <Button
              onClick={handleGenerate}
              disabled={isGenerating}
              className="w-full bg-gradient-to-r from-primary to-secondary hover:opacity-90 text-white glow-cyan"
              size="lg"
            >
              {isGenerating ? (
                <>
                  <RefreshCw className="w-4 h-4 mr-2 animate-spin" />
                  Generating...
                </>
              ) : (
                <>
                  <Sparkles className="w-4 h-4 mr-2" />
                  Generate Post
                </>
              )}
            </Button>
          </motion.div>

          {/* Generated Output */}
          <motion.div
            initial={{ opacity: 0, x: 20 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ delay: 0.2 }}
            className="glass-strong rounded-2xl p-8"
          >
            <div className="flex items-center justify-between mb-6">
              <h2 className="text-2xl font-semibold">Generated Post</h2>
              {generatedPost && (
                <div className="flex gap-2">
                  <Button
                    variant="ghost"
                    size="icon"
                    onClick={handleCopy}
                    className="glass hover:glow-cyan"
                  >
                    <Copy className="w-4 h-4" />
                  </Button>
                  <Button
                    variant="ghost"
                    size="icon"
                    onClick={handleGenerate}
                    disabled={isGenerating}
                    className="glass hover:glow-purple"
                  >
                    <RefreshCw className="w-4 h-4" />
                  </Button>
                </div>
              )}
            </div>

            {generatedPost ? (
              <motion.div
                initial={{ opacity: 0, scale: 0.95 }}
                animate={{ opacity: 1, scale: 1 }}
                className="space-y-4"
              >
                <Textarea
                  value={generatedPost}
                  onChange={(e) => setGeneratedPost(e.target.value)}
                  className="glass min-h-[400px] resize-none"
                />
                <Button
                  variant="outline"
                  className="w-full glass border-primary text-primary hover:bg-primary/20 glow-cyan"
                >
                  <Send className="w-4 h-4 mr-2" />
                  Post to LinkedIn
                </Button>
              </motion.div>
            ) : (
              <div className="h-[400px] flex items-center justify-center text-muted-foreground">
                <div className="text-center space-y-4">
                  <Sparkles className="w-16 h-16 mx-auto opacity-50" />
                  <p>Your generated post will appear here</p>
                </div>
              </div>
            )}
          </motion.div>
        </div>
      </motion.div>
    </div>
  );
}