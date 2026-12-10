# STATUS: FFXIV Gil Per Hour Gathering Planner

## What Was Built

A Python CLI tool (`gather_planner.py`) that:
- Reads gathering node data from a CSV file (node_name, item_name, spawn_time_minutes, price_gil)
- Calculates gil per hour for each node
- Returns the top 3 (or custom count) most profitable routes
- Works fully offline with no external dependencies

## How to Run

### Basic Usage
```bash
python3 gather_planner.py --csv example_nodes.csv
```

### Custom Route Count
```bash
python3 gather_planner.py --csv example_nodes.csv --top 5
```

### Help
```bash
python3 gather_planner.py --help
```

## Verification Results

### Tests: ✅ PASS (12/12)
```
test_gather_planner.py::TestCalculateGilPerHour::test_single_node_basic PASSED
test_gather_planner.py::TestCalculateGilPerHour::test_shorter_spawn_time PASSED
test_gather_planner.py::TestCalculateGilPerHour::test_longer_spawn_time PASSED
test_gather_planner.py::TestCalculateGilPerHour::test_edge_case_zero_spawn_time PASSED
test_gather_planner.py::TestParseCSV::test_parse_valid_csv PASSED
test_gather_planner.py::TestParseCSV::test_parse_csv_with_whitespace PASSED
test_gather_planner.py::TestParseCSV::test_parse_csv_missing_column PASSED
test_gather_planner.py::TestParseCSV::test_parse_csv_nonexistent_file PASSED
test_gather_planner.py::TestFindBestRoutes::test_find_top_3_routes PASSED
test_gather_planner.py::TestFindBestRoutes::test_find_top_1_route PASSED
test_gather_planner.py::TestFindBestRoutes::test_return_all_when_fewer_than_n PASSED
test_gather_planner.py::TestIntegration::test_full_workflow PASSED
```

### CLI Functionality: ✅ PASS
- CSV parsing works correctly
- Route ranking works correctly
- --top parameter works correctly
- Help output displays properly
- Error handling for missing files works
- Error handling for missing columns works

### Output Format: ✅ PASS
- Formatted table with rank, node name, item, gil/hour, spawn time
- Clear headers and separators
- Summary statistics

## Known Gaps

1. **Route optimization limitation**: Currently ranks single nodes by gil/hour. Does not calculate complex multi-node routes that account for travel time between nodes. This is intentional for simplicity and beginner-friendliness.

2. **No visual map**: Purely text-based output. No map visualization included.

3. **Single format**: Only accepts CSV input. No JSON or other formats supported.

4. **No persistent storage**: No caching of previous runs or history.

5. **No real-time market data**: Tool requires manual CSV input; no live FFXIV market board integration.

## Files Created

- `gather_planner.py` - Main CLI tool
- `test_gather_planner.py` - Pytest test suite (12 tests)
- `example_nodes.csv` - Sample data file
- `README.md` - Usage documentation
- `LICENSE` - MIT License (2026 Asdale Dynamics, LLC)
- `idea.md` - Project idea and validation document
- `STATUS.md` - This status file

## Git Status

Repository initialized with initial commit containing all project files.

## Next Steps (Optional Enhancements)

If expanded in the future:
- Add travel time between nodes for multi-node route optimization
- Support JSON input format
- Add caching/history features
- Add map visualization (optional curses/TUI)
- Add live FFXIV market board integration (network required)