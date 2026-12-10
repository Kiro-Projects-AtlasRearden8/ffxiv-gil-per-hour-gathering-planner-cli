#!/usr/bin/env python3
"""
Tests for FFXIV Gil Per Hour Gathering Planner
"""

import pytest
import tempfile
import os
from pathlib import Path

# Import the module
from gather_planner import (
    parse_csv,
    calculate_gil_per_hour,
    find_best_routes,
    print_routes
)


class TestCalculateGilPerHour:
    """Test gil per hour calculation"""
    
    def test_single_node_basic(self):
        """Test basic gil per hour calculation"""
        node = {
            'price_gil': 600,
            'spawn_time_minutes': 60
        }
        result = calculate_gil_per_hour(node)
        assert result == 600.0  # 600 gil per 1 hour
    
    def test_shorter_spawn_time(self):
        """Test with spawn time less than 1 hour"""
        node = {
            'price_gil': 300,
            'spawn_time_minutes': 30
        }
        result = calculate_gil_per_hour(node)
        assert result == 600.0  # 300 gil per 0.5 hour = 600 gil/hour
    
    def test_longer_spawn_time(self):
        """Test with spawn time more than 1 hour"""
        node = {
            'price_gil': 1200,
            'spawn_time_minutes': 180
        }
        result = calculate_gil_per_hour(node)
        assert result == 400.0  # 1200 gil per 3 hours = 400 gil/hour
    
    def test_edge_case_zero_spawn_time(self):
        """Test edge case - should handle gracefully"""
        node = {
            'price_gil': 100,
            'spawn_time_minutes': 0
        }
        result = calculate_gil_per_hour(node)
        # Should return infinity or very large number
        assert result == float('inf')


class TestParseCSV:
    """Test CSV parsing"""
    
    def test_parse_valid_csv(self):
        """Test parsing a valid CSV file"""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
            f.write("node_name,item_name,spawn_time_minutes,price_gil\n")
            f.write("Mossy Crag,Limestone,60,850\n")
            f.write("Mossy Crag,Alumen,45,720\n")
            csv_path = f.name
        
        try:
            nodes = parse_csv(csv_path)
            assert len(nodes) == 2
            assert nodes[0]['node_name'] == 'Mossy Crag'
            assert nodes[0]['item_name'] == 'Limestone'
            assert nodes[0]['spawn_time_minutes'] == 60
            assert nodes[0]['price_gil'] == 850
        finally:
            os.unlink(csv_path)
    
    def test_parse_csv_with_whitespace(self):
        """Test that whitespace is stripped from fields"""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
            f.write("node_name,item_name,spawn_time_minutes,price_gil\n")
            f.write("  Mossy Crag  ,  Limestone  ,  60  ,  850  \n")
            csv_path = f.name
        
        try:
            nodes = parse_csv(csv_path)
            assert nodes[0]['node_name'] == 'Mossy Crag'
            assert nodes[0]['item_name'] == 'Limestone'
        finally:
            os.unlink(csv_path)
    
    def test_parse_csv_missing_column(self):
        """Test that missing column raises error"""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
            f.write("node_name,item_name,price_gil\n")
            f.write("Mossy Crag,Limestone,850\n")
            csv_path = f.name
        
        try:
            with pytest.raises(KeyError):
                parse_csv(csv_path)
        finally:
            os.unlink(csv_path)
    
    def test_parse_csv_nonexistent_file(self):
        """Test that nonexistent file raises error"""
        with pytest.raises(FileNotFoundError):
            parse_csv("/nonexistent/path/to/file.csv")


class TestFindBestRoutes:
    """Test route finding"""
    
    def test_find_top_3_routes(self):
        """Test finding top 3 routes from list"""
        nodes = [
            {'node_name': 'Node A', 'item_name': 'Item A', 'spawn_time_minutes': 60, 'price_gil': 600},
            {'node_name': 'Node B', 'item_name': 'Item B', 'spawn_time_minutes': 30, 'price_gil': 300},
            {'node_name': 'Node C', 'item_name': 'Item C', 'spawn_time_minutes': 90, 'price_gil': 1200},
            {'node_name': 'Node D', 'item_name': 'Item D', 'spawn_time_minutes': 45, 'price_gil': 500},
        ]
        
        # Calculate expected gil/hour:
        # Node A: 600/1 = 600 gil/hour
        # Node B: 300/0.5 = 600 gil/hour
        # Node C: 1200/1.5 = 800 gil/hour
        # Node D: 500/0.75 = 666.67 gil/hour
        
        top_3 = find_best_routes(nodes, 3)
        
        assert len(top_3) == 3
        # Should be sorted by gil_per_hour descending
        assert top_3[0]['gil_per_hour'] >= top_3[1]['gil_per_hour']
        assert top_3[1]['gil_per_hour'] >= top_3[2]['gil_per_hour']
        # Node C should be first (800 gil/hour)
        assert top_3[0]['node_name'] == 'Node C'
    
    def test_find_top_1_route(self):
        """Test finding top 1 route"""
        nodes = [
            {'node_name': 'Node A', 'item_name': 'Item A', 'spawn_time_minutes': 60, 'price_gil': 600},
            {'node_name': 'Node B', 'item_name': 'Item B', 'spawn_time_minutes': 30, 'price_gil': 300},
        ]
        
        top_1 = find_best_routes(nodes, 1)
        
        assert len(top_1) == 1
        assert top_1[0]['gil_per_hour'] == 600.0
    
    def test_return_all_when_fewer_than_n(self):
        """Test returning all nodes when fewer than requested"""
        nodes = [
            {'node_name': 'Node A', 'item_name': 'Item A', 'spawn_time_minutes': 60, 'price_gil': 600},
        ]
        
        top_5 = find_best_routes(nodes, 5)
        
        assert len(top_5) == 1
        assert top_5[0]['node_name'] == 'Node A'


class TestIntegration:
    """Integration tests"""
    
    def test_full_workflow(self):
        """Test complete workflow from CSV to output"""
        csv_content = """node_name,item_name,spawn_time_minutes,price_gil
Black Shroud,Raen Leather,90,2500
Mossy Crag,Limestone,60,850
Limsa Lominsa,Raw Shrimp,30,680
"""
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
            f.write(csv_content)
            csv_path = f.name
        
        try:
            nodes = parse_csv(csv_path)
            routes = find_best_routes(nodes, 3)
            
            assert len(routes) == 3
            # Raen Leather should be first (2500/1.5 = 1666.67 gil/hour)
            assert routes[0]['node_name'] == 'Black Shroud'
            assert routes[0]['gil_per_hour'] == pytest.approx(1666.67, rel=0.01)
        finally:
            os.unlink(csv_path)