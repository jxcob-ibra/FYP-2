"""
Performance Profiler Module for SecureStego

Purpose:
Provides detailed performance profiling for video processing pipeline operations
to identify bottlenecks and measure optimization effectiveness.

This module is isolated from business logic to improve maintainability.

Profiling Workflow:
1. Track execution time for each pipeline stage
2. Track memory usage
3. Track disk I/O operations
4. Generate performance reports
5. Compare before/after metrics

Why This Exists:
- Identifies performance bottlenecks
- Measures optimization effectiveness
- Provides actionable insights
- Tracks resource utilization

Security Considerations:
- Read-only profiling
- Does not modify data
- Logs performance metrics only
- No sensitive data exposed
"""

import time
import logging
import psutil
import os
from typing import Dict, List, Optional
from contextlib import contextmanager
from dataclasses import dataclass, field
from datetime import datetime

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@dataclass
class ProfileMetric:
    """Represents a single performance metric."""
    name: str
    duration: float
    memory_mb: float
    disk_io_mb: float = 0.0
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat())


@dataclass
class PerformanceReport:
    """Represents a complete performance report."""
    operation: str
    total_duration: float
    metrics: List[ProfileMetric] = field(default_factory=list)
    peak_memory_mb: float = 0.0
    total_disk_io_mb: float = 0.0
    
    def add_metric(self, metric: ProfileMetric):
        """Add a metric to the report."""
        self.metrics.append(metric)
        self.peak_memory_mb = max(self.peak_memory_mb, metric.memory_mb)
        self.total_disk_io_mb += metric.disk_io_mb
    
    def get_summary(self) -> Dict:
        """Get summary statistics."""
        if not self.metrics:
            return {}
        
        durations = [m.duration for m in self.metrics]
        return {
            'operation': self.operation,
            'total_duration': self.total_duration,
            'num_stages': len(self.metrics),
            'peak_memory_mb': self.peak_memory_mb,
            'total_disk_io_mb': self.total_disk_io_mb,
            'avg_stage_duration': sum(durations) / len(durations),
            'slowest_stage': max(durations),
            'fastest_stage': min(durations)
        }


class PerformanceProfiler:
    """
    Profiles video processing pipeline performance.
    
    Why this exists:
    - Tracks execution time per stage
    - Monitors memory usage
    - Measures disk I/O
    - Generates performance reports
    
    Security Considerations:
    - Read-only profiling
    - Does not modify data
    - Logs metrics only
    - No sensitive data
    """
    
    def __init__(self):
        """Initialize the performance profiler."""
        logger.info("PerformanceProfiler initialized")
        self.current_report: Optional[PerformanceReport] = None
        self.process = psutil.Process()
    
    @contextmanager
    def profile_stage(self, stage_name: str):
        """
        Context manager to profile a single pipeline stage.
        
        Parameters:
        stage_name (str):
            Name of the stage being profiled.
            
        Yields:
            ProfileMetric for the stage.
        """
        start_time = time.time()
        start_memory = self._get_memory_mb()
        start_disk_io = self._get_disk_io_mb()
        
        try:
            yield
        finally:
            duration = time.time() - start_time
            memory_mb = self._get_memory_mb()
            disk_io_mb = self._get_disk_io_mb() - start_disk_io
            
            metric = ProfileMetric(
                name=stage_name,
                duration=duration,
                memory_mb=memory_mb,
                disk_io_mb=disk_io_mb
            )
            
            if self.current_report:
                self.current_report.add_metric(metric)
            
            logger.info(
                f"Stage '{stage_name}': {duration:.3f}s, "
                f"Memory: {memory_mb:.1f}MB, "
                f"Disk I/O: {disk_io_mb:.1f}MB"
            )
    
    def start_operation(self, operation_name: str):
        """
        Start profiling a new operation.
        
        Parameters:
        operation_name (str):
            Name of the operation being profiled.
        """
        self.current_report = PerformanceReport(
            operation=operation_name,
            total_duration=0.0
        )
        logger.info(f"Starting profiling for operation: {operation_name}")
    
    def end_operation(self) -> PerformanceReport:
        """
        End profiling and return the report.
        
        Returns:
        PerformanceReport: Complete performance report.
        """
        if self.current_report:
            self.current_report.total_duration = sum(m.duration for m in self.current_report.metrics)
            logger.info(f"Completed profiling for operation: {self.current_report.operation}")
            return self.current_report
        return None
    
    def _get_memory_mb(self) -> float:
        """Get current memory usage in MB."""
        try:
            return self.process.memory_info().rss / (1024 * 1024)
        except:
            return 0.0
    
    def _get_disk_io_mb(self) -> float:
        """Get cumulative disk I/O in MB."""
        try:
            io_counters = self.process.io_counters()
            return (io_counters.read_bytes + io_counters.write_bytes) / (1024 * 1024)
        except:
            return 0.0
    
    def compare_reports(self, before: PerformanceReport, after: PerformanceReport) -> Dict:
        """
        Compare two performance reports to measure improvement.
        
        Parameters:
        before (PerformanceReport):
            Report before optimization.
        after (PerformanceReport):
            Report after optimization.
            
        Returns:
        Dict: Comparison metrics showing improvement.
        """
        if not before or not after:
            return {}
        
        time_improvement = ((before.total_duration - after.total_duration) / before.total_duration * 100) if before.total_duration > 0 else 0
        memory_improvement = ((before.peak_memory_mb - after.peak_memory_mb) / before.peak_memory_mb * 100) if before.peak_memory_mb > 0 else 0
        disk_io_improvement = ((before.total_disk_io_mb - after.total_disk_io_mb) / before.total_disk_io_mb * 100) if before.total_disk_io_mb > 0 else 0
        
        return {
            'operation': f"{before.operation} -> {after.operation}",
            'time_improvement_percent': time_improvement,
            'memory_improvement_percent': memory_improvement,
            'disk_io_improvement_percent': disk_io_improvement,
            'before_duration': before.total_duration,
            'after_duration': after.total_duration,
            'before_memory_mb': before.peak_memory_mb,
            'after_memory_mb': after.peak_memory_mb,
            'before_disk_io_mb': before.total_disk_io_mb,
            'after_disk_io_mb': after.total_disk_io_mb
        }


# Global performance profiler instance
performance_profiler = PerformanceProfiler()
