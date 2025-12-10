import { motion } from "framer-motion";
import { Calendar, Clock, Plus } from "lucide-react";
import { Card } from "@/components/ui/card";
import { Button } from "@/components/ui/button";

const scheduledPosts = [
  {
    id: 1,
    content: "Example scheduled post about AI trends...",
    date: "2025-12-05",
    time: "09:00 AM",
    status: "pending",
  },
];

export default function Schedule() {
  return (
    <div className="min-h-screen p-8">
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        className="max-w-7xl mx-auto"
      >
        {/* Header */}
        <div className="mb-8 flex items-center justify-between">
          <div>
            <h1 className="text-4xl font-bold mb-2 gradient-text">Post Scheduler</h1>
            <p className="text-muted-foreground">Manage and schedule your LinkedIn posts</p>
          </div>
          <Button className="bg-gradient-to-r from-primary to-secondary hover:opacity-90 text-white glow-cyan">
            <Plus className="w-4 h-4 mr-2" />
            Schedule New Post
          </Button>
        </div>

        {/* Calendar View */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          {/* Calendar */}
          <motion.div
            initial={{ opacity: 0, x: -20 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ delay: 0.1 }}
            className="lg:col-span-2"
          >
            <Card className="glass-strong p-8">
              <div className="flex items-center gap-2 mb-6">
                <Calendar className="w-6 h-6 text-primary" />
                <h2 className="text-2xl font-semibold">December 2025</h2>
              </div>

              {/* Simple calendar grid */}
              <div className="grid grid-cols-7 gap-2">
                {["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"].map((day) => (
                  <div key={day} className="text-center text-sm text-muted-foreground font-semibold p-2">
                    {day}
                  </div>
                ))}
                {Array.from({ length: 35 }, (_, i) => {
                  const day = i - 2;
                  const isCurrentMonth = day > 0 && day <= 31;
                  const hasPost = day === 5;

                  return (
                    <motion.div
                      key={i}
                      whileHover={isCurrentMonth ? { scale: 1.05 } : {}}
                      className={`
                        aspect-square rounded-lg flex items-center justify-center text-sm
                        ${isCurrentMonth ? "glass cursor-pointer hover:glow-cyan" : "text-muted-foreground/30"}
                        ${hasPost ? "bg-primary/20 border-2 border-primary glow-cyan" : ""}
                      `}
                    >
                      {isCurrentMonth ? day : ""}
                      {hasPost && (
                        <div className="absolute bottom-1 w-1 h-1 rounded-full bg-primary"></div>
                      )}
                    </motion.div>
                  );
                })}
              </div>
            </Card>
          </motion.div>

          {/* Scheduled Posts List */}
          <motion.div
            initial={{ opacity: 0, x: 20 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ delay: 0.2 }}
            className="space-y-4"
          >
            <Card className="glass-strong p-6">
              <div className="flex items-center gap-2 mb-6">
                <Clock className="w-6 h-6 text-primary" />
                <h2 className="text-xl font-semibold">Upcoming Posts</h2>
              </div>

              {scheduledPosts.length === 0 ? (
                <div className="text-center py-12 text-muted-foreground">
                  <Calendar className="w-16 h-16 mx-auto mb-4 opacity-50" />
                  <p>No scheduled posts yet</p>
                </div>
              ) : (
                <div className="space-y-4">
                  {scheduledPosts.map((post) => (
                    <motion.div
                      key={post.id}
                      whileHover={{ scale: 1.02 }}
                      className="glass p-4 rounded-lg space-y-2"
                    >
                      <p className="text-sm line-clamp-2">{post.content}</p>
                      <div className="flex items-center gap-4 text-xs text-muted-foreground">
                        <span className="flex items-center gap-1">
                          <Calendar className="w-3 h-3" />
                          {post.date}
                        </span>
                        <span className="flex items-center gap-1">
                          <Clock className="w-3 h-3" />
                          {post.time}
                        </span>
                      </div>
                      <div className="flex gap-2 pt-2">
                        <Button size="sm" variant="ghost" className="flex-1 glass">
                          Edit
                        </Button>
                        <Button size="sm" variant="ghost" className="flex-1 glass text-destructive">
                          Delete
                        </Button>
                      </div>
                    </motion.div>
                  ))}
                </div>
              )}
            </Card>
          </motion.div>
        </div>
      </motion.div>
    </div>
  );
}
