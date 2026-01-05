#!/usr/bin/env python3
"""
Echo Chamber Analysis - Main Entry Point
A command-line tool for analyzing how news source bias shapes online communities.
"""

import argparse
import sys
from pathlib import Path

from config import (
    ensure_directories,
    get_reddit_config,
    DEFAULT_SUBREDDITS,
    COLLECTION_SETTINGS,
)


def print_banner():
    """Print the project banner."""
    banner = """
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║   Echo Chamber Analysis                                      ║
║   How News Source Bias Shapes Online Communities?            ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
    """
    print(banner)


def check_setup():
    """Check if the project is properly set up."""
    print("🔍 Checking project setup...")

    # Check if .env file exists
    env_file = Path('.env')
    if not env_file.exists():
        print("❌ Error: .env file not found!")
        print("\n📝 Please follow these steps:")
        print("   1. Copy .env.example to .env:")
        print("      cp .env.example .env")
        print("   2. Edit .env and add your Reddit API credentials")
        print("   3. Get credentials from: https://www.reddit.com/prefs/apps")
        return False

    # Check if Reddit credentials are configured
    try:
        get_reddit_config()
        print("✅ Reddit API credentials found")
    except ValueError as e:
        print(f"❌ Error: {e}")
        return False

    # Ensure directories exist
    ensure_directories()
    print("✅ Data directories ready")

    print("\n✅ Setup complete! You can now run the analysis.\n")
    return True


def run_collection():
    """Run the data collection process."""
    print("📊 Starting data collection...")
    print(f"   Subreddits: {', '.join(DEFAULT_SUBREDDITS)}")
    print(f"   Posts per subreddit: {COLLECTION_SETTINGS['num_posts']}")
    print(f"   Time period: {COLLECTION_SETTINGS['time_period']}")
    print("\n⏳ This may take 20-30 minutes. Please be patient...\n")

    # Import here to avoid loading heavy modules at startup
    try:
        import notebooks.NB01_data_collection as nb01
        print("✅ Data collection complete!")
        return True
    except Exception as e:
        print(f"❌ Error during data collection: {e}")
        return False


def run_processing():
    """Run the data processing pipeline."""
    print("⚙️  Starting data processing...")

    # Import here to avoid loading heavy modules at startup
    try:
        import notebooks.NB02_data_processing as nb02
        print("✅ Data processing complete!")
        return True
    except Exception as e:
        print(f"❌ Error during data processing: {e}")
        return False


def run_analysis():
    """Run the data analysis and visualization."""
    print("📈 Starting data analysis...")

    # Import here to avoid loading heavy modules at startup
    try:
        import notebooks.NB03_analysis as nb03
        print("✅ Data analysis complete!")
        print("\n📁 Visualizations saved to project root:")
        print("   - bar_chart.png: Post distribution by community")
        print("   - line_graph.png: Engagement and like rates")
        print("   - news_source.png: Top 15 news sources")
        return True
    except Exception as e:
        print(f"❌ Error during data analysis: {e}")
        return False


def run_full_pipeline():
    """Run the complete analysis pipeline."""
    print("🚀 Starting full analysis pipeline...\n")

    success = True

    # Step 1: Data Collection
    if not run_collection():
        success = False

    # Step 2: Data Processing
    if success and not run_processing():
        success = False

    # Step 3: Analysis
    if success and not run_analysis():
        success = False

    if success:
        print("\n🎉 Full pipeline completed successfully!")
        print("\n📊 Check the visualizations in the project root directory.")
    else:
        print("\n❌ Pipeline completed with errors. Please check the messages above.")

    return success


def main():
    """Main entry point for the CLI tool."""
    parser = argparse.ArgumentParser(
        description="Echo Chamber Analysis - Analyze how news source bias shapes online communities",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s setup           Check and configure the project
  %(prog)s collect         Collect data from Reddit
  %(prog)s process         Process and clean the data
  %(prog)s analyze         Analyze the data and create visualizations
  %(prog)s run             Run the complete pipeline (collect + process + analyze)

For more information, visit: https://github.com/LSE-ME204/me204-2025-project-junyumo
        """
    )

    subparsers = parser.add_subparsers(dest='command', help='Available commands')

    # Setup command
    subparsers.add_parser('setup', help='Check and configure the project')

    # Collect command
    subparsers.add_parser('collect', help='Collect data from Reddit')

    # Process command
    subparsers.add_parser('process', help='Process and clean the data')

    # Analyze command
    subparsers.add_parser('analyze', help='Analyze the data and create visualizations')

    # Run command
    subparsers.add_parser('run', help='Run the complete pipeline')

    args = parser.parse_args()

    # Print banner
    print_banner()

    # If no command is provided, show help
    if not args.command:
        parser.print_help()
        print("\n💡 Quick Start:")
        print("   1. Run 'python main.py setup' to check configuration")
        print("   2. Run 'python main.py run' to execute the full pipeline")
        return 0

    # Execute the requested command
    if args.command == 'setup':
        success = check_setup()
        return 0 if success else 1

    elif args.command == 'collect':
        if not check_setup():
            return 1
        success = run_collection()
        return 0 if success else 1

    elif args.command == 'process':
        success = run_processing()
        return 0 if success else 1

    elif args.command == 'analyze':
        success = run_analysis()
        return 0 if success else 1

    elif args.command == 'run':
        if not check_setup():
            return 1
        success = run_full_pipeline()
        return 0 if success else 1

    return 0


if __name__ == '__main__':
    sys.exit(main())
