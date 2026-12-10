#!/usr/bin/env python3
"""
FFXIV Gil Per Hour Gathering Planner

A CLI tool that takes a CSV of gathering node items, prices, and spawn times
and prints the best 3 routes by gil per hour.

Usage:
    python gather_planner.py --csv <path_to_csv>
    
CSV Format (required columns):
    node_name,item_name,spawn_time_minutes,price_gil
"""

import argparse
import csv
import sys
from pathlib import Path


def parse_csv(csv_path: str) -> list[dict]:
    """Parse the input CSV file and return list of gathering nodes."""
    nodes = []
    with open(csv_path, 'r', newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            node = {
                'node_name': row['node_name'].strip(),
                'item_name': row['item_name'].strip(),
                'spawn_time_minutes': float(row['spawn_time_minutes']),
                'price_gil': float(row['price_gil'])
            }
            nodes.append(node)
    return nodes


def calculate_gil_per_hour(node: dict) -> float:
    """
    Calculate gil per hour for a single node.
    
    Assumes node spawns once per spawn time period.
    """
    spawn_hours = node['spawn_time_minutes'] / 60.0
    if spawn_hours <= 0:
        return float('inf')
    return node['price_gil'] / spawn_hours


def find_best_routes(nodes: list[dict], top_n: int = 3) -> list[dict]:
    """
    Find the best routes by gil per hour.
    
    Since each node can be visited independently (or in any order),
    the best routes are simply the top N nodes by gil/hour.
    """
    # Add calculated gil_per_hour to each node
    for node in nodes:
        node['gil_per_hour'] = calculate_gil_per_hour(node)
    
    # Sort by gil_per_hour descending
    sorted_nodes = sorted(nodes, key=lambda x: x['gil_per_hour'], reverse=True)
    
    return sorted_nodes[:top_n]


def print_routes(routes: list[dict]) -> None:
    """Print the routes in a formatted table."""
    if not routes:
        print("No routes found.")
        return
    
    print("\n" + "=" * 80)
    print("TOP ROUTES BY GIL PER HOUR")
    print("=" * 80)
    
    # Table header
    print(f"{'Rank':<6}{'Node Name':<25}{'Item':<25}{'Gil/Hour':>15}{'Spawn Time':>15}")
    print("-" * 80)
    
    # Table rows
    for i, node in enumerate(routes, 1):
        print(f"{i:<6}"
              f"{node['node_name']:<25}"
              f"{node['item_name']:<25}"
              f"{node['gil_per_hour']:>15,.0f}"
              f"{node['spawn_time_minutes']:>14.0f} min")
    
    print("=" * 80)
    print(f"\nTotal nodes analyzed: {len(routes)}")
    print("Note: Routes are ranked by potential gil/hour based on single-node efficiency.\n")


def main():
    parser = argparse.ArgumentParser(
        description='FFXIV Gil Per Hour Gathering Planner - Find the most profitable gathering routes'
    )
    parser.add_argument(
        '--csv',
        type=str,
        required=True,
        help='Path to CSV file with gathering node data'
    )
    parser.add_argument(
        '--top',
        type=int,
        default=3,
        help='Number of top routes to display (default: 3)'
    )
    
    args = parser.parse_args()
    
    # Validate CSV file exists
    csv_path = Path(args.csv)
    if not csv_path.exists():
        print(f"Error: CSV file not found: {args.csv}")
        sys.exit(1)
    
    # Parse CSV
    try:
        nodes = parse_csv(args.csv)
    except KeyError as e:
        print(f"Error: Missing required column in CSV: {e}")
        print("Required columns: node_name, item_name, spawn_time_minutes, price_gil")
        sys.exit(1)
    except Exception as e:
        print(f"Error parsing CSV: {e}")
        sys.exit(1)
    
    if not nodes:
        print("Error: No nodes found in CSV file")
        sys.exit(1)
    
    # Find best routes
    routes = find_best_routes(nodes, args.top)
    
    # Print results
    print_routes(routes)


if __name__ == '__main__':
    main()