"""
C.O.R.T.E.X. GUI Module
Futuristic PyQt6 interface with animated visualizations
"""

import sys
import os
import time
import threading
from typing import Optional, Dict, Any
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                            QHBoxLayout, QLabel, QTextEdit, QPushButton, QFrame)
from PyQt6.QtCore import Qt, QTimer, QPropertyAnimation, QEasingCurve, QRect, pyqtSignal
from PyQt6.QtGui import QPainter, QPen, QBrush, QColor, QFont, QPixmap, QRadialGradient
import logging

# Add modules directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'modules'))

class AnimatedOrb(QWidget):
    """Animated orb widget for C.O.R.T.E.X. visualization"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.animation_phase = 0
        self.pulse_phase = 0
        self.wave_phase = 0
        self.is_listening = False
        self.is_processing = False
        self.is_speaking = False
        
        # Animation timer
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_animation)
        self.timer.start(50)  # 20 FPS
    
    def update_animation(self):
        """Update animation phases"""
        self.animation_phase += 0.1
        self.pulse_phase += 0.05
        self.wave_phase += 0.03
        self.update()
    
    def set_state(self, state: str):
        """Set orb state (dormant, listening, processing, speaking)"""
        self.is_listening = state == "listening"
        self.is_processing = state == "processing"
        self.is_speaking = state == "speaking"
        self.update()
    
    def paintEvent(self, event):
        """Paint the animated orb"""
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        
        # Get widget dimensions
        width = self.width()
        height = self.height()
        center_x = width // 2
        center_y = height // 2
        
        # Calculate orb size and position
        base_size = min(width, height) // 3
        
        if self.is_listening:
            # Bright white, expanding orb
            size = base_size + int(20 * abs(self.pulse_phase % 1 - 0.5))
            color = QColor(255, 255, 255, 200)
        elif self.is_processing:
            # Swirling energy effect
            size = base_size + int(15 * abs(self.pulse_phase % 1 - 0.5))
            color = QColor(100, 200, 255, 180)
        elif self.is_speaking:
            # Gentle pulsing
            size = base_size + int(10 * abs(self.pulse_phase % 1 - 0.5))
            color = QColor(255, 200, 100, 160)
        else:
            # Dormant state - slow breathing
            size = base_size + int(5 * abs(self.pulse_phase % 2 - 1))
            color = QColor(150, 150, 150, 100)
        
        # Create radial gradient
        gradient = QRadialGradient(center_x, center_y, size)
        gradient.setColorAt(0, color)
        gradient.setColorAt(0.7, QColor(color.red(), color.green(), color.blue(), color.alpha() // 2))
        gradient.setColorAt(1, QColor(color.red(), color.green(), color.blue(), 0))
        
        # Draw orb
        painter.setBrush(QBrush(gradient))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.drawEllipse(center_x - size//2, center_y - size//2, size, size)
        
        # Draw sound waves if listening
        if self.is_listening:
            self._draw_sound_waves(painter, center_x, center_y, size)
        
        # Draw energy swirls if processing
        if self.is_processing:
            self._draw_energy_swirls(painter, center_x, center_y, size)
    
    def _draw_sound_waves(self, painter, center_x, center_y, orb_size):
        """Draw sound waves around the orb"""
        painter.setPen(QPen(QColor(255, 255, 255, 100), 2))
        
        for i in range(3):
            wave_radius = orb_size // 2 + 20 + i * 15
            wave_phase = self.wave_phase + i * 0.5
            wave_amplitude = 5 * abs(wave_phase % 1 - 0.5)
            
            # Draw wave circle
            painter.drawEllipse(
                center_x - wave_radius//2 + int(wave_amplitude),
                center_y - wave_radius//2 + int(wave_amplitude),
                wave_radius,
                wave_radius
            )
    
    def _draw_energy_swirls(self, painter, center_x, center_y, orb_size):
        """Draw energy swirls for processing state"""
        painter.setPen(QPen(QColor(100, 200, 255, 150), 3))
        
        for i in range(2):
            angle = self.animation_phase + i * 3.14
            radius = orb_size // 2 + 10
            x = center_x + int(radius * 0.7 * (angle % 6.28))
            y = center_y + int(radius * 0.7 * ((angle + 1.57) % 6.28))
            
            painter.drawPoint(x, y)


class CORTEXGUI(QMainWindow):
    """Main C.O.R.T.E.X. GUI window"""
    
    # Signals
    activation_requested = pyqtSignal()
    shutdown_requested = pyqtSignal()
    
    def __init__(self):
        super().__init__()
        self.logger = logging.getLogger(__name__)
        self.init_ui()
        self.setup_animations()
        
    def init_ui(self):
        """Initialize the user interface"""
        self.setWindowTitle("C.O.R.T.E.X. - Cognitive Operational Response & Task Execution Matrix")
        self.setGeometry(100, 100, 800, 600)
        
        # Set window properties
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        
        # Create central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(20, 20, 20, 20)
        
        # Create orb widget
        self.orb = AnimatedOrb()
        self.orb.setMinimumSize(200, 200)
        self.orb.setMaximumSize(300, 300)
        
        # Status label
        self.status_label = QLabel("C.O.R.T.E.X. - Dormant")
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.status_label.setStyleSheet("""
            QLabel {
                color: #00ff00;
                font-size: 18px;
                font-weight: bold;
                background: rgba(0, 0, 0, 100);
                padding: 10px;
                border-radius: 10px;
            }
        """)
        
        # Information display
        self.info_display = QTextEdit()
        self.info_display.setMaximumHeight(150)
        self.info_display.setStyleSheet("""
            QTextEdit {
                background: rgba(0, 0, 0, 150);
                color: #00ff00;
                border: 2px solid #00ff00;
                border-radius: 10px;
                padding: 10px;
                font-family: 'Courier New', monospace;
            }
        """)
        self.info_display.setReadOnly(True)
        
        # Control buttons
        button_layout = QHBoxLayout()
        
        self.activate_button = QPushButton("Activate C.O.R.T.E.X.")
        self.activate_button.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #00ff00, stop:1 #008800);
                color: black;
                border: 2px solid #00ff00;
                border-radius: 10px;
                padding: 10px;
                font-weight: bold;
                font-size: 14px;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #00ff00, stop:1 #00aa00);
            }
            QPushButton:pressed {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #008800, stop:1 #006600);
            }
        """)
        self.activate_button.clicked.connect(self.activate_cortex)
        
        self.shutdown_button = QPushButton("Shutdown")
        self.shutdown_button.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #ff0000, stop:1 #880000);
                color: white;
                border: 2px solid #ff0000;
                border-radius: 10px;
                padding: 10px;
                font-weight: bold;
                font-size: 14px;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #ff0000, stop:1 #aa0000);
            }
        """)
        self.shutdown_button.clicked.connect(self.shutdown_cortex)
        
        button_layout.addWidget(self.activate_button)
        button_layout.addWidget(self.shutdown_button)
        
        # Add widgets to layout
        main_layout.addWidget(self.orb, alignment=Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(self.status_label)
        main_layout.addWidget(self.info_display)
        main_layout.addLayout(button_layout)
        
        # Set background
        self.setStyleSheet("""
            QMainWindow {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1, 
                    stop:0 #000011, stop:0.5 #000033, stop:1 #000011);
            }
        """)
    
    def setup_animations(self):
        """Setup window animations"""
        # Fade in animation
        self.fade_animation = QPropertyAnimation(self, b"windowOpacity")
        self.fade_animation.setDuration(1000)
        self.fade_animation.setStartValue(0.0)
        self.fade_animation.setEndValue(1.0)
        self.fade_animation.setEasingCurve(QEasingCurve.Type.OutCubic)
        self.fade_animation.start()
    
    def activate_cortex(self):
        """Activate C.O.R.T.E.X."""
        self.orb.set_state("listening")
        self.status_label.setText("C.O.R.T.E.X. - Listening...")
        self.add_info("🎤 Listening for voice input...")
        self.activation_requested.emit()
    
    def shutdown_cortex(self):
        """Shutdown C.O.R.T.E.X."""
        self.shutdown_requested.emit()
        self.close()
    
    def set_state(self, state: str, message: str = ""):
        """Set C.O.R.T.E.X. state"""
        self.orb.set_state(state)
        
        state_messages = {
            "dormant": "C.O.R.T.E.X. - Dormant",
            "listening": "C.O.R.T.E.X. - Listening...",
            "processing": "C.O.R.T.E.X. - Processing...",
            "speaking": "C.O.R.T.E.X. - Speaking..."
        }
        
        self.status_label.setText(state_messages.get(state, "C.O.R.T.E.X. - Unknown"))
        
        if message:
            self.add_info(message)
    
    def add_info(self, message: str):
        """Add information to the display"""
        timestamp = time.strftime("%H:%M:%S")
        formatted_message = f"[{timestamp}] {message}"
        self.info_display.append(formatted_message)
        
        # Auto-scroll to bottom
        scrollbar = self.info_display.verticalScrollBar()
        scrollbar.setValue(scrollbar.maximum())
    
    def clear_info(self):
        """Clear information display"""
        self.info_display.clear()
    
    def mousePressEvent(self, event):
        """Handle mouse press for window dragging"""
        if event.button() == Qt.MouseButton.LeftButton:
            self.drag_position = event.globalPosition().toPoint() - self.frameGeometry().topLeft()
            event.accept()
    
    def mouseMoveEvent(self, event):
        """Handle mouse move for window dragging"""
        if event.buttons() == Qt.MouseButton.LeftButton and hasattr(self, 'drag_position'):
            self.move(event.globalPosition().toPoint() - self.drag_position)
            event.accept()
    
    def keyPressEvent(self, event):
        """Handle key press events"""
        if event.key() == Qt.Key.Key_Escape:
            self.close()
        elif event.key() == Qt.Key.Key_Space:
            self.activate_cortex()
        elif event.key() == Qt.Key.Key_Q:
            self.shutdown_cortex()
    
    def closeEvent(self, event):
        """Handle window close event"""
        self.shutdown_requested.emit()
        event.accept()


class CORTEXGUIManager:
    """Manager for C.O.R.T.E.X. GUI integration"""
    
    def __init__(self, cortex_app):
        """Initialize GUI manager with C.O.R.T.E.X. app reference"""
        self.cortex_app = cortex_app
        self.gui = None
        self.gui_thread = None
        self.logger = logging.getLogger(__name__)
    
    def start_gui(self):
        """Start the GUI in a separate thread"""
        if self.gui_thread and self.gui_thread.isRunning():
            return
        
        self.gui_thread = threading.Thread(target=self._run_gui, daemon=True)
        self.gui_thread.start()
    
    def _run_gui(self):
        """Run the GUI application"""
        try:
            app = QApplication(sys.argv)
            self.gui = CORTEXGUI()
            
            # Connect signals
            self.gui.activation_requested.connect(self._handle_activation)
            self.gui.shutdown_requested.connect(self._handle_shutdown)
            
            # Show GUI
            self.gui.show()
            
            # Start event loop
            app.exec()
            
        except Exception as e:
            self.logger.error(f"GUI error: {e}")
    
    def _handle_activation(self):
        """Handle activation request from GUI"""
        if self.cortex_app and not self.cortex_app.is_active:
            self.cortex_app._on_wake_word_detected()
    
    def _handle_shutdown(self):
        """Handle shutdown request from GUI"""
        if self.cortex_app:
            self.cortex_app.shutdown()
    
    def update_state(self, state: str, message: str = ""):
        """Update GUI state"""
        if self.gui:
            self.gui.set_state(state, message)
    
    def add_info(self, message: str):
        """Add information to GUI"""
        if self.gui:
            self.gui.add_info(message)
    
    def shutdown_gui(self):
        """Shutdown the GUI"""
        if self.gui:
            self.gui.close()


# Example usage and testing
if __name__ == "__main__":
    # Configure logging
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
    
    # Test the GUI
    print("Testing C.O.R.T.E.X. GUI")
    
    app = QApplication(sys.argv)
    gui = CORTEXGUI()
    
    # Simulate state changes
    def simulate_states():
        states = [
            ("dormant", "System ready"),
            ("listening", "Listening for voice input..."),
            ("processing", "Processing command..."),
            ("speaking", "Speaking response..."),
            ("dormant", "Returning to dormant state")
        ]
        
        for i, (state, message) in enumerate(states):
            QTimer.singleShot(i * 2000, lambda s=state, m=message: gui.set_state(s, m))
    
    # Start simulation
    simulate_states()
    
    gui.show()
    sys.exit(app.exec())
