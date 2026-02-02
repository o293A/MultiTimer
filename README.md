# ⏱️ Multi-Timer

A professional multi-timer application with visual indicators, temporary timers, and save/load functionality. Perfect for managing multiple countdowns simultaneously.

## ✨ Features

### ⏰ Timer Management
- **Multiple Timers**: Run unlimited timers simultaneously
- **Individual Controls**: Start/stop each timer independently
- **Quick Reset**: Reset button for each timer
- **Visual Status**: Color-coded indicators
  - 🟢 **Green**: Timer stopped/ready
  - 🟡 **Yellow**: Timer running
  - 🔴 **Red**: Timer finished

### 💾 Persistence
- **Save Profiles**: Export timer configurations to JSON
- **Load Profiles**: Import saved timer sets
- **Quick Setup**: Reuse favorite timer combinations

### ⚡ Temporary Timers
- **On-the-fly Creation**: Add quick timers during session
- **Auto-delete**: Removes automatically when finished
- **Visual Distinction**: Marked as "(temp)" in interface

### 🎨 Visual Alerts
- **Per-timer Flash**: Individual red flash when timer completes
- **Full Window Flash**: Entire window flashes red on any completion
- **Color Coding**: Time display changes color based on state

### 🪟 Clean Interface
- **Dark Theme**: Modern, easy-on-eyes design
- **Transparent Background**: Pink (#FFC0CB) transparency
- **Minimal Controls**: Simple, intuitive buttons
- **Compact Display**: Efficient use of space

## 📦 Installation

### Requirements
```bash
# No external dependencies - uses built-in tkinter
python --version  # Requires Python 3.7+
```

## 🚀 Usage

### Launch
```bash
python MultiTimer.py
```

### Setup Window

1. **Add Timers**: Click `+` button
2. **Configure Timer**:
   - Enter title
   - Set hours, minutes, seconds
   - Click "Add"
3. **Manage List**:
   - View all configured timers
   - Delete with `X` button
4. **Save/Load**:
   - Save: Export current set
   - Load: Import saved set
5. **Launch**: Click "Start Timers"

### Timer Window

**Controls per Timer**:
- **Green Button** (with circle): Start/Stop timer
  - Click when green → starts timer (turns red)
  - Click when red → stops timer (turns green)
- **Gray Button** (reset): Reset to original time
- **Time Display**: Shows remaining time

**Temporary Timer**:
- Click green `+` button at bottom
- Opens same dialog as setup
- Timer marked as "(temp)"
- Auto-deletes when finished

### Status Colors

| Color | Meaning |
|-------|---------|
| Green | Stopped/Ready to start |
| Yellow | Currently running |
| Red | Finished (00:00:00) |

### Visual Effects

**Timer Completion**:
1. Individual timer flashes red
2. Entire window flashes red for 2 seconds
3. Timer resets automatically (permanent timers)
4. Temporary timers are removed

## 💾 Save/Load Files

### File Format
JSON files containing timer configurations:
```json
[
    {
        "title": "Workout",
        "hours": 0,
        "minutes": 30,
        "seconds": 0
    },
    {
        "title": "Break",
        "hours": 0,
        "minutes": 5,
        "seconds": 0
    }
]
```

### Usage
- **Save**: Creates `.json` file with all current timers
- **Load**: Replaces current timers with loaded set
- **Multiple Profiles**: Create different files for different scenarios

## 🎯 Use Cases

### Productivity
```
- 25 min: Work Session
- 5 min: Short Break
- 15 min: Long Break
```

### Cooking
```
- 12 min: Pasta
- 20 min: Sauce
- 8 min: Vegetables
```

### Exercise
```
- 30 sec: Plank
- 45 sec: Rest
- 1 min: Cardio
```

### Study
```
- 50 min: Study Block
- 10 min: Break
- 2 hours: Project Time
```

## 🔧 Technical Details

### Architecture
- **Class-based**: Clean OOP design
- **Threading**: Each timer runs in separate thread
- **Event-driven**: Tkinter event loop
- **JSON Persistence**: Human-readable save format

### Timer Behavior
- **Independent**: Each timer runs separately
- **Thread-safe**: No interference between timers
- **Accurate**: Uses `time.sleep(1)` for precision
- **Callback System**: Notifies parent on completion

### Window Properties
- **Transparent**: Pink background is see-through
- **Borderless**: Clean, minimal frame
- **Resizable**: Adapts to content
- **Always On Top**: Stays visible (timer window)

## ⚙️ Configuration

### Default Settings
- **Window**: 400x500px (setup), auto-sized (timers)
- **Theme**: Dark (#2b2b2b)
- **Update Rate**: 100ms display refresh
- **Flash Duration**: 500ms per flash

## ⚠️ Troubleshooting

### Timer not starting
- Check if time is set to 00:00:00 (must be > 0)
- Click green button (not gray reset button)
- Verify timer isn't already running

### Can't see timer window
- Check if behind other windows
- Close and restart application
- Ensure display is connected

### Save/Load not working
- Verify write permissions in directory
- Check JSON file isn't corrupted
- Ensure valid file extension (.json or .txt)

### Timers losing accuracy
- Normal: ~1 second drift over long periods
- Acceptable for general use
- For critical timing, use system timer

### Window transparency not working
- Transparency uses pink (#FFC0CB)
- May not work on all systems
- Background will appear solid on incompatible systems

## 📝 Tips & Best Practices

1. **Organization**: Use descriptive timer names
2. **Save Profiles**: Create profiles for different activities
3. **Temporary Timers**: Use for one-off countdowns
4. **Reset Often**: Reset finished timers immediately for next use
5. **Batch Creation**: Set up all timers before starting any

## 🎨 Color Legend

### Control Buttons
- **Green Circle**: Start button (stopped state)
- **Red Square**: Stop button (running state)
- **Gray Circle**: Reset button (always available)
- **Green +**: Add temporary timer

### Time Display
- **White**: Timer stopped/ready
- **Yellow**: Timer running
- **Red**: Timer finished (00:00:00)

### Background Effects
- **Black**: Normal state
- **Red Flash**: Timer completion alert

## 🔐 Privacy & Data

- **Local Only**: No internet connection
- **No Tracking**: Zero data collection
- **File Storage**: Only JSON saves you create
- **Portable**: No installation, no registry entries

---

**Version**: 1.0  
**Python**: 3.7+  
**Dependencies**: None (uses built-in tkinter)  
**Platform**: Windows, macOS, Linux  
**Made by**: Loïs Beeckmans & IA