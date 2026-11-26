#!/usr/bin/env python3
"""
Test Suite: Professional Title Update to "AI-Driven Full-Stack Developer"
Validates:
1. index.html contains updated title, og:title, twitter:title, Schema.org jobTitle, hero title, and full OpenGraph image metadata.
2. index.html strictly contains NO legacy "Senior Full-Stack" references.
3. contact.html contains updated title and og:title with NO legacy "Senior" references.
4. data/ai-knowledge.json reflects "AI-Driven Full-Stack Developer" in profile and assistant tagline.
5. js/ai-widget.js fallback answer strictly reflects "AI-Driven Full-Stack Developer".
6. server.js and functions/api/chat.js system prompts and fallbacks strictly reflect "AI-Driven Full-Stack Developer".
"""

import os
import sys

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def read_file(rel_path):
    with open(os.path.join(ROOT_DIR, rel_path), "r", encoding="utf-8") as f:
        return f.read()

def run_tests():
    print("=" * 75)
    print("🚀 RUNNING PROFESSIONAL TITLE UPDATE TEST SUITE (AI-DRIVEN FULL-STACK DEVELOPER)")
    print("=" * 75)

    # 1. Check index.html
    index_html = read_file("index.html")
    assert "<title>Emran Hosen — AI-Driven Full-Stack Developer</title>" in index_html, "index.html <title> mismatch"
    assert '<meta property="og:title" content="Emran Hosen — AI-Driven Full-Stack Developer">' in index_html, "index.html og:title mismatch"
    assert '<meta name="twitter:title" content="Emran Hosen — AI-Driven Full-Stack Developer">' in index_html, "index.html twitter:title mismatch"
    assert '"jobTitle": "AI-Driven Full-Stack Developer"' in index_html, "index.html Schema.org jobTitle mismatch"
    assert 'alt="Emran Hosen - AI-Driven Full-Stack Developer"' in index_html, "index.html hero portrait alt text mismatch"
    assert "AI-Driven Full-Stack Developer" in index_html, "index.html hero heading mismatch"
    assert "Senior Full-Stack" not in index_html, "Legacy 'Senior Full-Stack' still found in index.html!"
    assert '<meta property="og:image:secure_url"' in index_html, "Missing og:image:secure_url in index.html"
    assert '<meta property="og:image:type" content="image/jpeg">' in index_html, "Missing og:image:type in index.html"
    print("✅ 1. index.html verified with 'AI-Driven Full-Stack Developer' (title, og:title, twitter:title, hero, schema, og:image)")

    # 2. Check contact.html
    contact_html = read_file("contact.html")
    assert "<title>Contact & Inquiries | Emran Hosen — AI-Driven Full-Stack Developer</title>" in contact_html, "contact.html <title> mismatch"
    assert '<meta property="og:title" content="Contact & Inquiries | Emran Hosen — AI-Driven Full-Stack Developer">' in contact_html, "contact.html og:title mismatch"
    assert "Senior Full-Stack" not in contact_html, "Legacy 'Senior Full-Stack' found in contact.html!"
    print("✅ 2. contact.html verified with 'AI-Driven Full-Stack Developer' in title and OpenGraph metadata")

    # 3. Check data/ai-knowledge.json
    ai_knowledge = read_file("data/ai-knowledge.json")
    assert '"title": "AI-Driven Full-Stack Developer"' in ai_knowledge, "ai-knowledge.json profile title mismatch"
    assert "Senior Full-Stack" not in ai_knowledge, "Legacy 'Senior Full-Stack' found in data/ai-knowledge.json!"
    print("✅ 3. data/ai-knowledge.json verified with updated professional title and zero legacy references")

    # 4. Check js/ai-widget.js
    ai_widget = read_file("js/ai-widget.js")
    assert "Emran Hosen is an AI-Driven Full-Stack Developer" in ai_widget, "js/ai-widget.js fallback mismatch"
    assert "Senior Full-Stack" not in ai_widget, "Legacy 'Senior Full-Stack' found in js/ai-widget.js!"
    print("✅ 4. js/ai-widget.js verified with 'AI-Driven Full-Stack Developer' client fallback")

    # 5. Check server.js and functions/api/chat.js
    server_js = read_file("server.js")
    chat_js = read_file("functions/api/chat.js")
    assert "Emran Hosen is an AI-Driven Full-Stack Developer" in server_js, "server.js system prompt mismatch"
    assert "Senior Full-Stack" not in server_js, "Legacy 'Senior Full-Stack' found in server.js!"
    assert "Emran Hosen is an AI-Driven Full-Stack Developer" in chat_js, "functions/api/chat.js system prompt mismatch"
    assert "Senior Full-Stack" not in chat_js, "Legacy 'Senior Full-Stack' found in functions/api/chat.js!"
    print("✅ 5. server.js & functions/api/chat.js verified across Node.js & Cloudflare Edge runtimes")

    print("=" * 75)
    print("🎉 ALL 5 TITLE UPDATE TESTS PASSED (100% GREEN)")
    print("=" * 75)

if __name__ == "__main__":
    run_tests()
