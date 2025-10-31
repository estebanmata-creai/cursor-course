#!/usr/bin/env python3
"""
Test Runner Script
Run tests with different configurations and generate coverage reports
"""

import os
import sys
import subprocess
import argparse
from pathlib import Path

# Add the project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

def run_command(command, description):
    """Run a command and return the result"""
    print(f"\n{'='*60}")
    print(f"Running: {description}")
    print(f"Command: {command}")
    print(f"{'='*60}")
    
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    
    if result.stdout:
        print("STDOUT:")
        print(result.stdout)
    
    if result.stderr:
        print("STDERR:")
        print(result.stderr)
    
    return result.returncode == 0

def run_unit_tests():
    """Run unit tests only"""
    command = "pytest tests/unit/ -v --cov=src --cov-report=term-missing --cov-report=html:htmlcov"
    return run_command(command, "Unit Tests")

def run_integration_tests():
    """Run integration tests only"""
    command = "pytest tests/integration/ -v --cov=src --cov-report=term-missing --cov-report=html:htmlcov"
    return run_command(command, "Integration Tests")

def run_e2e_tests():
    """Run E2E tests only"""
    command = "pytest tests/e2e/ -v --cov=src --cov-report=term-missing --cov-report=html:htmlcov"
    return run_command(command, "E2E Tests")

def run_all_tests():
    """Run all tests"""
    command = "pytest tests/ -v --cov=src --cov-report=term-missing --cov-report=html:htmlcov --cov-report=xml:coverage.xml"
    return run_command(command, "All Tests")

def run_specific_tests(test_path):
    """Run specific tests"""
    command = f"pytest {test_path} -v --cov=src --cov-report=term-missing"
    return run_command(command, f"Specific Tests: {test_path}")

def run_tests_by_marker(marker):
    """Run tests by marker"""
    command = f"pytest -m {marker} -v --cov=src --cov-report=term-missing"
    return run_command(command, f"Tests with marker: {marker}")

def run_fast_tests():
    """Run fast tests only (exclude slow tests)"""
    command = "pytest -m 'not slow' -v --cov=src --cov-report=term-missing"
    return run_command(command, "Fast Tests (excluding slow tests)")

def run_coverage_report():
    """Generate coverage report"""
    command = "coverage report --show-missing"
    return run_command(command, "Coverage Report")

def run_coverage_html():
    """Generate HTML coverage report"""
    command = "coverage html"
    return run_command(command, "HTML Coverage Report")

def run_coverage_xml():
    """Generate XML coverage report"""
    command = "coverage xml"
    return run_command(command, "XML Coverage Report")

def clean_coverage():
    """Clean coverage files"""
    commands = [
        "coverage erase",
        "rm -rf htmlcov",
        "rm -f coverage.xml"
    ]
    
    for cmd in commands:
        run_command(cmd, f"Cleaning: {cmd}")

def install_dependencies():
    """Install test dependencies"""
    command = "pip install -r requirements.txt"
    return run_command(command, "Installing Dependencies")

def main():
    """Main function"""
    parser = argparse.ArgumentParser(description="E-commerce Backend Test Runner")
    parser.add_argument("--unit", action="store_true", help="Run unit tests only")
    parser.add_argument("--integration", action="store_true", help="Run integration tests only")
    parser.add_argument("--e2e", action="store_true", help="Run E2E tests only")
    parser.add_argument("--all", action="store_true", help="Run all tests")
    parser.add_argument("--fast", action="store_true", help="Run fast tests only")
    parser.add_argument("--marker", type=str, help="Run tests with specific marker")
    parser.add_argument("--path", type=str, help="Run specific test path")
    parser.add_argument("--coverage", action="store_true", help="Generate coverage report")
    parser.add_argument("--coverage-html", action="store_true", help="Generate HTML coverage report")
    parser.add_argument("--coverage-xml", action="store_true", help="Generate XML coverage report")
    parser.add_argument("--clean", action="store_true", help="Clean coverage files")
    parser.add_argument("--install", action="store_true", help="Install dependencies")
    parser.add_argument("--verbose", "-v", action="store_true", help="Verbose output")
    
    args = parser.parse_args()
    
    # Change to project directory
    os.chdir(project_root)
    
    success = True
    
    if args.install:
        success &= install_dependencies()
    
    if args.clean:
        clean_coverage()
    
    if args.unit:
        success &= run_unit_tests()
    elif args.integration:
        success &= run_integration_tests()
    elif args.e2e:
        success &= run_e2e_tests()
    elif args.fast:
        success &= run_fast_tests()
    elif args.marker:
        success &= run_tests_by_marker(args.marker)
    elif args.path:
        success &= run_specific_tests(args.path)
    elif args.all:
        success &= run_all_tests()
    else:
        # Default: run all tests
        success &= run_all_tests()
    
    if args.coverage:
        success &= run_coverage_report()
    
    if args.coverage_html:
        success &= run_coverage_html()
    
    if args.coverage_xml:
        success &= run_coverage_xml()
    
    if success:
        print(f"\n{'='*60}")
        print("✅ All tests completed successfully!")
        print(f"{'='*60}")
        sys.exit(0)
    else:
        print(f"\n{'='*60}")
        print("❌ Some tests failed!")
        print(f"{'='*60}")
        sys.exit(1)

if __name__ == "__main__":
    main()
