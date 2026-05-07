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
            print(f"[!] Failed to read settings.json: {e}")
            sys.exit(1)

    # Initialize hierarchy
    if "general" not in data:
        data["general"] = {}
    if "plan" not in data["general"]:
        data["general"]["plan"] = {}
    if "model" not in data:
        data["model"] = {}
    
    # Force enable Plan Mode intelligent routing (Plan: Pro, Execute: Flash)
    data["general"]["plan"]["modelRouting"] = True
    
    # Set global default model to auto mode
    if "name" not in data["model"] or not data["model"]["name"].startswith("auto"):
        data["model"]["name"] = "auto-gemini-3"

    # Write file
    os.makedirs(os.path.dirname(settings_path), exist_ok=True)
    with open(settings_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    print("\n[+] Successfully configured Gemini CLI Auto Model Routing!")
    print("=========================================================================")
    print("[Target] Plan Mode Routing Strategy:")
    print("   - Deep Thinking & Architecture Q&A (Phases 0-R) -> Routes to `gemini-3.1-pro`")
    print("   - Final Execution, Code Generation & Self-Check (Phase R+1) -> Routes to `gemini-3.0-flash`")
    print("=========================================================================\n")
    print("[i] Best Practice Usage:")
    print('    Run in terminal: gemini --plan "Start Lazy UI Redesign"')
    print("    (The CLI will automatically intercept and execute the dual-model relay, drastically saving Quota!)\n")

if __name__ == "__main__":
    setup_auto_routing()
