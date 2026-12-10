# FFXIV Gil Per Hour Gathering Planner

A CLI tool for Final Fantasy XIV players that calculates the most profitable gathering routes by gil per hour.

**By Asdale Dynamics, LLC** | Beginner-friendly AI tools and guides for everyone

## Overview

This tool helps FFXIV gatherers (miners, botanists) maximize their gil income by analyzing gathering nodes and calculating which routes yield the best gil per hour. Simply provide a CSV file with your node data, and the tool will rank the top routes for you.

## Features

- ✅ Calculate gil per hour for any gathering node
- ✅ Find top 3 most profitable routes automatically
- ✅ Local-first: no network required, works offline
- ✅ Simple CSV input format
- ✅ Fast command-line interface

## Installation

No installation required! This is a single Python script.

**Requirements:**
- Python 3.7 or higher
- No external dependencies (uses only standard library)

## Usage

### Basic Command

```bash
python gather_planner.py --csv <path_to_your_csv>
```

### With Custom Route Count

```bash
python gather_planner.py --csv <path_to_your_csv> --top 5
```

### Example CSV Format

Create a CSV file with these columns:

```csv
node_name,item_name,spawn_time_minutes,price_gil
Mossy Crag,Limestone,60,850
Coerthas Western Highlands,Mt. Gulg Iron Ore,45,1200
Black Shroud,Raen Leather,90,2500
Gridania,Auroracite,120,1800
```

### Full Example

```bash
# Clone or download the tool
git clone <repository-url>

# Run with example data
python gather_planner.py --csv example_nodes.csv

# Or with your own data
python gather_planner.py --csv my_gathering_nodes.csv --top 5
```

## CSV Format Reference

| Column | Required | Description |
|--------|----------|-------------|
| `node_name` | Yes | Name of the gathering node |
| `item_name` | Yes | Name of the item gathered |
| `spawn_time_minutes` | Yes | Average spawn time in minutes (e.g., 60 for 1 hour) |
| `price_gil` | Yes | Current market price in gil |

## How It Works

The tool calculates gil per hour using this formula:

```
Gil Per Hour = Price (gil) / Spawn Time (hours)
```

For example:
- Node with 600 gil item spawning every 60 minutes = 600 gil/hour
- Node with 300 gil item spawning every 30 minutes = 600 gil/hour
- Node with 1200 gil item spawning every 180 minutes = 400 gil/hour

The tool ranks all nodes by this calculation and returns the top N routes.

## Testing

Run the test suite with pytest:

```bash
pytest test_gather_planner.py -v
```

## License

MIT License

Copyright (c) 2026 Asdale Dynamics, LLC

## Credits

Created by Asdale Dynamics, LLC | [dylanasdale.github.io](https://dylanasdale.github.io)

---

*Beginner-friendly AI tools and guides for everyone*