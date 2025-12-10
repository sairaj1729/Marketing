import { motion } from "framer-motion";
import { Settings, Key, User, Bell } from "lucide-react";
import { Card } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Switch } from "@/components/ui/switch";

export default function SettingsPage() {
  return (
    <div className="min-h-screen p-8">
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        className="max-w-4xl mx-auto"
      >
        {/* Header */}
        <div className="mb-8">
          <h1 className="text-4xl font-bold mb-2 gradient-text">Settings</h1>
          <p className="text-muted-foreground">Manage your account and preferences</p>
        </div>

        <div className="space-y-6">
          {/* LinkedIn Connection */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.1 }}
          >
            <Card className="glass-strong p-8">
              <div className="flex items-center gap-2 mb-6">
                <User className="w-6 h-6 text-primary" />
                <h2 className="text-2xl font-semibold">LinkedIn Connection</h2>
              </div>

              <div className="space-y-4">
                <div className="glass p-4 rounded-lg flex items-center justify-between">
                  <div>
                    <p className="font-semibold">LinkedIn Account</p>
                    <p className="text-sm text-muted-foreground">Not connected</p>
                  </div>
                  <Button className="bg-gradient-to-r from-primary to-secondary hover:opacity-90 text-white">
                    Connect LinkedIn
                  </Button>
                </div>
              </div>
            </Card>
          </motion.div>

          {/* API Keys */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.2 }}
          >
            <Card className="glass-strong p-8">
              <div className="flex items-center gap-2 mb-6">
                <Key className="w-6 h-6 text-primary" />
                <h2 className="text-2xl font-semibold">API Configuration</h2>
              </div>

              <div className="space-y-4">
                <div>
                  <Label htmlFor="linkedin-client-id">LinkedIn Client ID</Label>
                  <Input
                    id="linkedin-client-id"
                    type="password"
                    placeholder="Enter your LinkedIn Client ID"
                    className="glass mt-2"
                  />
                </div>
                <div>
                  <Label htmlFor="linkedin-client-secret">LinkedIn Client Secret</Label>
                  <Input
                    id="linkedin-client-secret"
                    type="password"
                    placeholder="Enter your LinkedIn Client Secret"
                    className="glass mt-2"
                  />
                </div>
                <Button className="w-full bg-gradient-to-r from-secondary to-accent hover:opacity-90 text-white">
                  Save API Keys
                </Button>
              </div>
            </Card>
          </motion.div>

          {/* Notifications */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.3 }}
          >
            <Card className="glass-strong p-8">
              <div className="flex items-center gap-2 mb-6">
                <Bell className="w-6 h-6 text-primary" />
                <h2 className="text-2xl font-semibold">Notifications</h2>
              </div>

              <div className="space-y-4">
                <div className="flex items-center justify-between glass p-4 rounded-lg">
                  <div>
                    <p className="font-semibold">Post Reminders</p>
                    <p className="text-sm text-muted-foreground">Get notified before scheduled posts</p>
                  </div>
                  <Switch />
                </div>
                <div className="flex items-center justify-between glass p-4 rounded-lg">
                  <div>
                    <p className="font-semibold">Engagement Alerts</p>
                    <p className="text-sm text-muted-foreground">Notifications for high-performing posts</p>
                  </div>
                  <Switch />
                </div>
                <div className="flex items-center justify-between glass p-4 rounded-lg">
                  <div>
                    <p className="font-semibold">Weekly Reports</p>
                    <p className="text-sm text-muted-foreground">Receive weekly performance summaries</p>
                  </div>
                  <Switch />
                </div>
              </div>
            </Card>
          </motion.div>
        </div>
      </motion.div>
    </div>
  );
}
