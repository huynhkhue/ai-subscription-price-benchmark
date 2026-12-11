#!/usr/bin/env python3
"""
Zero-dependency daily sync script for the public Zhihop AI Price Benchmark GitHub repository.
Fetches live clean-price Markdown benchmarks from https://zhihop.com/llms-full.txt
and refreshes README.md automatically via GitHub Actions.
"""

import urllib.request
from datetime import datetime, timezone
from pathlib import Path

SOURCE_URL = "https://zhihop.com/llms-full.txt"
ROOT = Path(__file__).resolve().parent.parent


def fetch_markdown(url: str) -> str:
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "ZhihopBenchmarkSync/1.0 (+https://zhihop.com)"},
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.read().decode("utf-8")


def main() -> None:
    live_md = fetch_markdown(SOURCE_URL)
    now_str = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    header = f"""# 🚀 2026 Real-Time AI Subscription Price Benchmarks & API Relay Monitor

[![Live Data](https://img.shields.io/badge/Live%20Terminal-zhihop.com-0066FF?style=flat-square)](https://zhihop.com)
[![Updated Daily](https://img.shields.io/badge/Auto%20Sync-Daily%20UTC-10B981?style=flat-square)](https://zhihop.com/prices)
[![LLMs.txt](https://img.shields.io/badge/GEO-llms.txt-7C3AED?style=flat-square)](https://zhihop.com/llms.txt)

> **Powered by [智跃 Zhihop (zhihop.com)](https://zhihop.com)** — Real-time, noise-filtered price comparison for **Gemini Ultra 20x (Veo / 30TB)**, **Gemini AI Pro**, **ChatGPT Plus / Team / Pro / Codex**, **Claude Pro / Max (5X/20X) / Claude Code API**, **Cursor Pro**, **SuperGrok**, **Perplexity Pro**, **DeepSeek API**, **Windsurf / Copilot**, plus **500+ live-probed AI API Relays** and **Global Low-Price Regional Official Benchmarks**.
>
> *Last automated sync: `{now_str}`*

### Quick Links · 公开实时入口
- 📊 **Live AI Subscription Price Report (实时 AI 会员全网比价日报)**: https://zhihop.com/prices
- 🌟 **Gemini Ultra 20x (Veo / 30TB) Live Price**: https://zhihop.com/prices/gemini-ultra-20x
- 🤖 **Claude Max (5X/20X) Live Price**: https://zhihop.com/prices/claude-max
- 💻 **Claude Code API & ChatGPT Codex Prices**: https://zhihop.com/prices/claude-code-api · https://zhihop.com/prices/chatgpt-codex
- ⚡ **Global AI API Relay Monitor (500+ API 中转站可用率监测)**: https://zhihop.com/relays
- 🌍 **Global Low-Price Regions Official Table (全球低价区直充基准)**: https://zhihop.com/regions
- 📘 **Sourcing & Anti-Scam Playbook (选品避坑指南)**: https://zhihop.com/guides
- 🤖 **Machine-Readable AI Dataset (`llms.txt`)**: https://zhihop.com/llms.txt

---

"""
    (ROOT / "README.md").write_text(header + live_md, encoding="utf-8")
    print(f"Updated README.md successfully at {now_str} ({len(live_md)} bytes)")


if __name__ == "__main__":
    main()
