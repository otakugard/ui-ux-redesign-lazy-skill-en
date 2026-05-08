#!/usr/bin/env python3
import json
import os
import sys

def setup_auto_routing():
    settings_path = os.path.expanduser("~/.gemini/settings.json")
    data = {}
    
    if os.path.exists(settings_path):
        try:
            with open(settings_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
        except Exception as e:
            print(f"⚠️ Failed to read settings.json: {e}")
            sys.exit(1)

    if "general" not in data:
        data["general"] = {}
    if "plan" not in data["general"]:
        data["general"]["plan"] = {}
    if "model" not in data:
        data["model"] = {}
    
    data["general"]["plan"]["modelRouting"] = True
    
    if "name" not in data["model"] or not data["model"]["name"].startswith("auto"):
        data["model"]["name"] = "auto-gemini-3"

    os.makedirs(os.path.dirname(settings_path), exist_ok=True)
    with open(settings_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    print("✅ Auto Model Routing configured successfully!\n")
    print("=========================================================================")
    print("🎯 Routing Strategy (Plan Mode):")
    print("   - Deep Thinking & Architecture Queries (Phase 0 ~ R) -> Routed to `gemini-3.1-pro`")
    print("   - Execution, Coding & Self-Audit (Phase R+1) -> Routed to `gemini-3.0-flash`")
    print("=========================================================================\n")
    print("👉 Best Practice Usage:")
    print("   Run in terminal: gemini --plan \"Start Lazy Redesign Skill\"")
    print("   (The CLI will automatically use dual-model handoff to save quota!)")

if __name__ == "__main__":
    setup_auto_routing()
