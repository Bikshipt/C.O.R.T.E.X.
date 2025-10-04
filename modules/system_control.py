"""
C.O.R.T.E.X. System Control Module
Advanced system monitoring, control, and automation capabilities
"""

import psutil
import os
import platform
import subprocess
import logging
from typing import Dict, List, Any, Optional
import time
from datetime import datetime
import json

class SystemController:
    """
    Advanced system control and monitoring for C.O.R.T.E.X.
    Provides comprehensive system information and control capabilities
    """
    
    def __init__(self):
        """Initialize system controller"""
        self.logger = logging.getLogger(__name__)
        self.system_info = self._get_system_info()
        self.logger.info("System controller initialized")
    
    def _get_system_info(self) -> Dict[str, Any]:
        """Get comprehensive system information"""
        try:
            return {
                'platform': platform.system(),
                'platform_version': platform.version(),
                'architecture': platform.architecture()[0],
                'processor': platform.processor(),
                'hostname': platform.node(),
                'python_version': platform.python_version(),
                'boot_time': datetime.fromtimestamp(psutil.boot_time()).isoformat()
            }
        except Exception as e:
            self.logger.error(f"Failed to get system info: {e}")
            return {}
    
    def get_system_status(self) -> Dict[str, Any]:
        """Get current system status"""
        try:
            # CPU information
            cpu_percent = psutil.cpu_percent(interval=1)
            cpu_count = psutil.cpu_count()
            cpu_freq = psutil.cpu_freq()
            
            # Memory information
            memory = psutil.virtual_memory()
            swap = psutil.swap_memory()
            
            # Disk information
            disk = psutil.disk_usage('/')
            
            # Network information
            network = psutil.net_io_counters()
            
            # Battery information (if available)
            battery = None
            try:
                battery = psutil.sensors_battery()
            except:
                pass
            
            return {
                'timestamp': datetime.now().isoformat(),
                'cpu': {
                    'usage_percent': cpu_percent,
                    'count': cpu_count,
                    'frequency': {
                        'current': cpu_freq.current if cpu_freq else None,
                        'min': cpu_freq.min if cpu_freq else None,
                        'max': cpu_freq.max if cpu_freq else None
                    }
                },
                'memory': {
                    'total': memory.total,
                    'available': memory.available,
                    'used': memory.used,
                    'percent': memory.percent,
                    'swap_total': swap.total,
                    'swap_used': swap.used,
                    'swap_percent': swap.percent
                },
                'disk': {
                    'total': disk.total,
                    'used': disk.used,
                    'free': disk.free,
                    'percent': disk.percent
                },
                'network': {
                    'bytes_sent': network.bytes_sent,
                    'bytes_recv': network.bytes_recv,
                    'packets_sent': network.packets_sent,
                    'packets_recv': network.packets_recv
                },
                'battery': {
                    'percent': battery.percent if battery else None,
                    'power_plugged': battery.power_plugged if battery else None,
                    'time_left': str(battery.secsleft) if battery and battery.secsleft != psutil.POWER_TIME_UNLIMITED else None
                } if battery else None
            }
        except Exception as e:
            self.logger.error(f"Failed to get system status: {e}")
            return {}
    
    def get_running_processes(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get top running processes by CPU usage"""
        try:
            processes = []
            for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
                try:
                    processes.append({
                        'pid': proc.info['pid'],
                        'name': proc.info['name'],
                        'cpu_percent': proc.info['cpu_percent'],
                        'memory_percent': proc.info['memory_percent']
                    })
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    continue
            
            # Sort by CPU usage and return top processes
            processes.sort(key=lambda x: x['cpu_percent'], reverse=True)
            return processes[:limit]
        except Exception as e:
            self.logger.error(f"Failed to get running processes: {e}")
            return []
    
    def get_network_connections(self) -> List[Dict[str, Any]]:
        """Get active network connections"""
        try:
            connections = []
            for conn in psutil.net_connections(kind='inet'):
                connections.append({
                    'family': conn.family.name,
                    'type': conn.type.name,
                    'local_address': f"{conn.laddr.ip}:{conn.laddr.port}" if conn.laddr else None,
                    'remote_address': f"{conn.raddr.ip}:{conn.raddr.port}" if conn.raddr else None,
                    'status': conn.status,
                    'pid': conn.pid
                })
            return connections[:20]  # Limit to 20 connections
        except Exception as e:
            self.logger.error(f"Failed to get network connections: {e}")
            return []
    
    def get_disk_usage(self) -> List[Dict[str, Any]]:
        """Get disk usage for all mounted drives"""
        try:
            disks = []
            for partition in psutil.disk_partitions():
                try:
                    usage = psutil.disk_usage(partition.mountpoint)
                    disks.append({
                        'device': partition.device,
                        'mountpoint': partition.mountpoint,
                        'fstype': partition.fstype,
                        'total': usage.total,
                        'used': usage.used,
                        'free': usage.free,
                        'percent': (usage.used / usage.total) * 100
                    })
                except PermissionError:
                    continue
            return disks
        except Exception as e:
            self.logger.error(f"Failed to get disk usage: {e}")
            return []
    
    def get_system_alerts(self) -> List[Dict[str, Any]]:
        """Get system alerts and warnings"""
        alerts = []
        
        try:
            # Check CPU usage
            cpu_percent = psutil.cpu_percent(interval=1)
            if cpu_percent > 80:
                alerts.append({
                    'type': 'warning',
                    'message': f'High CPU usage: {cpu_percent:.1f}%',
                    'timestamp': datetime.now().isoformat()
                })
            
            # Check memory usage
            memory = psutil.virtual_memory()
            if memory.percent > 85:
                alerts.append({
                    'type': 'warning',
                    'message': f'High memory usage: {memory.percent:.1f}%',
                    'timestamp': datetime.now().isoformat()
                })
            
            # Check disk usage
            disk = psutil.disk_usage('/')
            if disk.percent > 90:
                alerts.append({
                    'type': 'critical',
                    'message': f'Low disk space: {disk.percent:.1f}% used',
                    'timestamp': datetime.now().isoformat()
                })
            
            # Check battery (if available)
            try:
                battery = psutil.sensors_battery()
                if battery and battery.percent < 20 and not battery.power_plugged:
                    alerts.append({
                        'type': 'warning',
                        'message': f'Low battery: {battery.percent:.1f}%',
                        'timestamp': datetime.now().isoformat()
                    })
            except:
                pass
            
        except Exception as e:
            self.logger.error(f"Failed to check system alerts: {e}")
        
        return alerts
    
    def execute_command(self, command: str) -> Dict[str, Any]:
        """Execute system command safely"""
        try:
            # Whitelist of safe commands
            safe_commands = [
                'dir', 'ls', 'pwd', 'whoami', 'hostname',
                'date', 'time', 'echo', 'type', 'cat'
            ]
            
            # Check if command is safe
            cmd_parts = command.split()
            if not cmd_parts or cmd_parts[0].lower() not in safe_commands:
                return {
                    'success': False,
                    'output': 'Command not allowed for security reasons',
                    'error': 'Command not in whitelist'
                }
            
            # Execute command
            result = subprocess.run(
                command,
                shell=True,
                capture_output=True,
                text=True,
                timeout=10
            )
            
            return {
                'success': result.returncode == 0,
                'output': result.stdout,
                'error': result.stderr,
                'return_code': result.returncode
            }
            
        except subprocess.TimeoutExpired:
            return {
                'success': False,
                'output': '',
                'error': 'Command timed out',
                'return_code': -1
            }
        except Exception as e:
            return {
                'success': False,
                'output': '',
                'error': str(e),
                'return_code': -1
            }
    
    def get_environment_variables(self) -> Dict[str, str]:
        """Get important environment variables"""
        important_vars = [
            'PATH', 'USER', 'USERNAME', 'HOME', 'TEMP', 'TMP',
            'COMPUTERNAME', 'OS', 'PROCESSOR_ARCHITECTURE'
        ]
        
        env_vars = {}
        for var in important_vars:
            value = os.environ.get(var)
            if value:
                env_vars[var] = value
        
        return env_vars
    
    def get_system_uptime(self) -> Dict[str, Any]:
        """Get system uptime information"""
        try:
            boot_time = psutil.boot_time()
            uptime_seconds = time.time() - boot_time
            
            days = int(uptime_seconds // 86400)
            hours = int((uptime_seconds % 86400) // 3600)
            minutes = int((uptime_seconds % 3600) // 60)
            seconds = int(uptime_seconds % 60)
            
            return {
                'uptime_seconds': uptime_seconds,
                'uptime_formatted': f"{days}d {hours}h {minutes}m {seconds}s",
                'boot_time': datetime.fromtimestamp(boot_time).isoformat(),
                'current_time': datetime.now().isoformat()
            }
        except Exception as e:
            self.logger.error(f"Failed to get uptime: {e}")
            return {}
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get system performance summary"""
        try:
            status = self.get_system_status()
            alerts = self.get_system_alerts()
            uptime = self.get_system_uptime()
            
            # Calculate performance score (0-100)
            cpu_score = max(0, 100 - status.get('cpu', {}).get('usage_percent', 0))
            memory_score = max(0, 100 - status.get('memory', {}).get('percent', 0))
            disk_score = max(0, 100 - status.get('disk', {}).get('percent', 0))
            
            performance_score = (cpu_score + memory_score + disk_score) / 3
            
            return {
                'performance_score': performance_score,
                'status': 'excellent' if performance_score > 80 else 'good' if performance_score > 60 else 'fair' if performance_score > 40 else 'poor',
                'alerts_count': len(alerts),
                'uptime': uptime.get('uptime_formatted', 'Unknown'),
                'recommendations': self._get_performance_recommendations(status, alerts)
            }
        except Exception as e:
            self.logger.error(f"Failed to get performance summary: {e}")
            return {}
    
    def _get_performance_recommendations(self, status: Dict, alerts: List) -> List[str]:
        """Get performance improvement recommendations"""
        recommendations = []
        
        cpu_percent = status.get('cpu', {}).get('usage_percent', 0)
        memory_percent = status.get('memory', {}).get('percent', 0)
        disk_percent = status.get('disk', {}).get('percent', 0)
        
        if cpu_percent > 70:
            recommendations.append("Consider closing unnecessary applications to reduce CPU usage")
        
        if memory_percent > 80:
            recommendations.append("Close applications to free up memory or consider adding more RAM")
        
        if disk_percent > 85:
            recommendations.append("Free up disk space by deleting unnecessary files")
        
        if len(alerts) > 3:
            recommendations.append("Multiple system alerts detected - consider system maintenance")
        
        if not recommendations:
            recommendations.append("System performance is good - no immediate actions needed")
        
        return recommendations


# Example usage and testing
if __name__ == "__main__":
    # Configure logging
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
    
    # Test the system controller
    print("Testing C.O.R.T.E.X. System Controller")
    
    controller = SystemController()
    
    # Test system status
    print("\nSystem Status:")
    status = controller.get_system_status()
    print(f"CPU Usage: {status.get('cpu', {}).get('usage_percent', 0):.1f}%")
    print(f"Memory Usage: {status.get('memory', {}).get('percent', 0):.1f}%")
    print(f"Disk Usage: {status.get('disk', {}).get('percent', 0):.1f}%")
    
    # Test alerts
    print("\nSystem Alerts:")
    alerts = controller.get_system_alerts()
    for alert in alerts:
        print(f"- {alert['type'].upper()}: {alert['message']}")
    
    # Test performance summary
    print("\nPerformance Summary:")
    perf = controller.get_performance_summary()
    print(f"Performance Score: {perf.get('performance_score', 0):.1f}/100")
    print(f"Status: {perf.get('status', 'Unknown')}")
    print(f"Uptime: {perf.get('uptime', 'Unknown')}")
    
    # Test recommendations
    print("\nRecommendations:")
    for rec in perf.get('recommendations', []):
        print(f"- {rec}")
    
    print("\nSystem controller test completed!")
