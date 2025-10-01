#!/usr/bin/env python3
"""
Script to analyze all research files and extract key information for synthesis
"""

import os
import glob

def read_file_content(filepath):
    """Read and return file content"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        return f"Error reading {filepath}: {str(e)}"

def analyze_research_files():
    """Analyze all research files and extract key information"""
    
    research_files = [
        "./research/official-docs/rabbit-r1-official-specifications.md",
        "./research/official-docs/developer-mode-access-procedures.md", 
        "./research/technical-specs/execution-environment-analysis.md",
        "./research/technical-specs/security-analysis-findings.md",
        "./research/technical-specs/local-development-environment-requirements.md",
        "./research/technical-specs/development-workflows-and-testing.md",
        "./research/community-resources/developer-community-analysis.md",
        "./research/community-resources/local-development-community-resources.md",
        "./research/comprehensive-research-summary.md"
    ]
    
    print("=== RABBIT R1 RESEARCH FILE ANALYSIS ===\n")
    
    for filepath in research_files:
        if os.path.exists(filepath):
            print(f"📄 FILE: {filepath}")
            print("=" * 60)
            content = read_file_content(filepath)
            print(content[:2000])  # Print first 2000 chars to understand content
            if len(content) > 2000:
                print(f"\n... [FILE CONTINUES - Total length: {len(content)} characters] ...\n")
            print("\n" + "="*80 + "\n")
        else:
            print(f"❌ FILE NOT FOUND: {filepath}\n")

if __name__ == "__main__":
    analyze_research_files()