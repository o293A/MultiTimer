import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import threading
import time
import json

class Timer:
    def __init__(self, title, hours, minutes, seconds, is_temporary=False):
        self.title = title
        self.total_seconds = hours * 3600 + minutes * 60 + seconds
        self.remaining_seconds = self.total_seconds
        self.is_running = False
        self.thread = None
        self.on_finish_callback = None  # callback to call when timer finishes
        self.is_temporary = is_temporary  # New: marks if the timer is temporary
        
    def start(self):
        if not self.is_running and self.remaining_seconds > 0:
            self.is_running = True
            self.thread = threading.Thread(target=self._countdown)
            self.thread.daemon = True
            self.thread.start()
    
    def stop(self):
        self.is_running = False
    
    def reset(self):
        self.is_running = False
        self.remaining_seconds = self.total_seconds
    
    def _countdown(self):
        while self.is_running and self.remaining_seconds > 0:
            time.sleep(1)
            if self.is_running:
                self.remaining_seconds -= 1
        
        if self.remaining_seconds == 0:
            self.is_running = False
            if self.on_finish_callback:
                self.on_finish_callback(self)  # Calls the parent function (MultiTimerApp)
    
    def get_time_string(self):
        hours = self.remaining_seconds // 3600
        minutes = (self.remaining_seconds % 3600) // 60
        seconds = self.remaining_seconds % 60
        return f"{hours:02d}:{minutes:02d}:{seconds:02d}"

class MultiTimerApp:
    def __init__(self):
        self.timers = []
        self.setup_window = None
        self.timer_window = None
        self.timer_widgets = []
        self.update_job = None
        
        self.create_setup_window()
    
    def create_setup_window(self):
        self.setup_window = tk.Tk()
        self.setup_window.title("Timer Configuration")
        self.setup_window.geometry("400x500")
        self.setup_window.configure(bg='#2b2b2b')
        
        # Style for widgets
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('Dark.TFrame', background='#2b2b2b')
        style.configure('Dark.TLabel', background='#2b2b2b', foreground='white')
        style.configure('Dark.TButton', background='#404040', foreground='white')
        style.configure('Dark.TEntry', fieldbackground='#404040', foreground='white')
        
        # Main frame
        main_frame = ttk.Frame(self.setup_window, style='Dark.TFrame')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # + button
        add_button = tk.Button(main_frame, text="+", font=("Arial", 20), 
                              bg='#404040', fg='white', command=self.add_timer_dialog)
        add_button.pack(pady=10)
        
        # Frame for timer list
        self.timers_list_frame = ttk.Frame(main_frame, style='Dark.TFrame')
        self.timers_list_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Save/Load buttons
        buttons_frame = ttk.Frame(main_frame, style='Dark.TFrame')
        buttons_frame.pack(pady=10)
        
        save_button = tk.Button(buttons_frame, text="Save", 
                               font=("Arial", 10), bg='#404040', fg='white',
                               command=self.save_timers_to_file)
        save_button.pack(side=tk.LEFT, padx=5)
        
        load_button = tk.Button(buttons_frame, text="Load", 
                               font=("Arial", 10), bg='#404040', fg='white',
                               command=self.load_timers_from_file)
        load_button.pack(side=tk.LEFT, padx=5)
        
        # Button to launch timer interface
        start_button = tk.Button(main_frame, text="Start Timers", 
                                font=("Arial", 12), bg='#404040', fg='white',
                                command=self.start_timers_window)
        start_button.pack(pady=10)
        
        self.setup_window.mainloop()
    
    def add_timer_dialog(self):
        dialog = tk.Toplevel(self.setup_window)
        dialog.title("New Timer")
        dialog.geometry("300x250")
        dialog.configure(bg='#2b2b2b')
        dialog.grab_set()
        
        # Title
        tk.Label(dialog, text="Title:", bg='#2b2b2b', fg='white').pack(pady=5)
        title_entry = tk.Entry(dialog, bg='#404040', fg='white')
        title_entry.pack(pady=5)
        
        # Hours
        tk.Label(dialog, text="Hours:", bg='#2b2b2b', fg='white').pack(pady=5)
        hours_entry = tk.Entry(dialog, bg='#404040', fg='white')
        hours_entry.pack(pady=5)
        hours_entry.insert(0, "0")
        
        # Minutes
        tk.Label(dialog, text="Minutes:", bg='#2b2b2b', fg='white').pack(pady=5)
        minutes_entry = tk.Entry(dialog, bg='#404040', fg='white')
        minutes_entry.pack(pady=5)
        minutes_entry.insert(0, "0")
        
        # Seconds
        tk.Label(dialog, text="Seconds:", bg='#2b2b2b', fg='white').pack(pady=5)
        seconds_entry = tk.Entry(dialog, bg='#404040', fg='white')
        seconds_entry.pack(pady=5)
        seconds_entry.insert(0, "0")
        
        def save_timer():
            try:
                title = title_entry.get() or f"Timer {len(self.timers) + 1}"
                hours = int(hours_entry.get() or 0)
                minutes = int(minutes_entry.get() or 0)
                seconds = int(seconds_entry.get() or 0)
                
                if hours < 0 or minutes < 0 or seconds < 0:
                    raise ValueError("Values cannot be negative")
                
                if hours == 0 and minutes == 0 and seconds == 0:
                    raise ValueError("Timer must have at least 1 second")
                
                timer = Timer(title, hours, minutes, seconds)
                self.timers.append(timer)
                self.update_timers_list()
                dialog.destroy()
                
            except ValueError as e:
                messagebox.showerror("Error", f"Invalid values: {e}")
        
        tk.Button(dialog, text="Add", bg='#404040', fg='white', 
                 command=save_timer).pack(pady=10)
    
    def update_timers_list(self):
        # Clear existing list
        for widget in self.timers_list_frame.winfo_children():
            widget.destroy()
        
        # Display all timers
        for i, timer in enumerate(self.timers):
            frame = tk.Frame(self.timers_list_frame, bg='#404040')
            frame.pack(fill=tk.X, pady=2, padx=5)
            
            tk.Label(frame, text=f"{timer.title} - {timer.get_time_string()}", 
                    bg='#404040', fg='white').pack(side=tk.LEFT, padx=10)
            
            tk.Button(frame, text="X", bg='#ff4444', fg='white',
                     command=lambda idx=i: self.remove_timer(idx)).pack(side=tk.RIGHT)

            timer.on_finish_callback = self.timer_finished
    
    def save_timers_to_file(self):
        if not self.timers:
            messagebox.showwarning("No timers", "No timers to save.")
            return
        
        file_path = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON files", "*.json"), ("Text files", "*.txt")],
            title="Save timers"
        )
        
        if file_path:
            try:
                timers_data = []
                for timer in self.timers:
                    timers_data.append({
                        'title': timer.title,
                        'total_seconds': timer.total_seconds
                    })
                
                with open(file_path, 'w', encoding='utf-8') as f:
                    json.dump(timers_data, f, indent=2, ensure_ascii=False)
                
                messagebox.showinfo("Success", "Timers saved successfully!")
            except Exception as e:
                messagebox.showerror("Error", f"Error while saving: {e}")
    
    def load_timers_from_file(self):
        file_path = filedialog.askopenfilename(
            filetypes=[("JSON files", "*.json"), ("Text files", "*.txt")],
            title="Load timers"
        )
        
        if file_path:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    timers_data = json.load(f)
                
                # Clear current timers
                self.timers = []
                
                # Load new timers
                for data in timers_data:
                    total_seconds = data['total_seconds']
                    hours = total_seconds // 3600
                    minutes = (total_seconds % 3600) // 60
                    seconds = total_seconds % 60
                    
                    timer = Timer(data['title'], hours, minutes, seconds)
                    self.timers.append(timer)
                
                self.update_timers_list()
                messagebox.showinfo("Success", f"{len(self.timers)} timers loaded successfully!")
                
            except Exception as e:
                messagebox.showerror("Error", f"Error while loading: {e}")
    
    def remove_timer(self, index):
        if 0 <= index < len(self.timers):
            self.timers.pop(index)
            self.update_timers_list()
    
    def start_timers_window(self):
        if not self.timers:
            messagebox.showwarning("No timers", "Add at least one timer before continuing.")
            return
        
        self.setup_window.destroy()
        self.create_timer_window()
    
    def create_timer_window(self):
        self.timer_window = tk.Tk()
        self.timer_window.title("Timers")
        self.timer_window.configure(bg='black')
        self.timer_window.attributes('-alpha', 1.0)  # Completely visible
        self.timer_window.attributes('-topmost', True)  # Always on top
        
        # Make window background transparent/invisible
        self.timer_window.configure(bg='pink')
        self.timer_window.wm_attributes('-transparentcolor', 'pink')
        
        # Main frame for timers (transparent background now)
        main_frame = tk.Frame(self.timer_window, bg='pink')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Create widgets for each timer
        self.timer_widgets = []
        for i, timer in enumerate(self.timers):
            self.create_timer_widget(main_frame, timer, i)
        
        # NEW: Green + button at bottom to add temporary timer
        add_temp_button = tk.Canvas(main_frame, width=40, height=40, bg='pink', highlightthickness=0)
        add_temp_button.pack(pady=10)
        
        # Draw green cross +
        add_temp_button.create_oval(2, 2, 38, 38, fill='green', outline='green')
        add_temp_button.create_line(20, 10, 20, 30, fill='white', width=3)
        add_temp_button.create_line(10, 20, 30, 20, fill='white', width=3)
        
        add_temp_button.bind("<Button-1>", lambda e: self.add_temporary_timer())
        
        # Start updating
        self.update_timers_display()
        
        # Handle window closing
        self.timer_window.protocol("WM_DELETE_WINDOW", self.close_app)
        self.timer_window.mainloop()
    
    def add_temporary_timer(self):
        """Adds a temporary timer from the timers window"""
        dialog = tk.Toplevel(self.timer_window)
        dialog.title("Temporary Timer")
        dialog.geometry("300x200")
        dialog.configure(bg='#2b2b2b')
        dialog.grab_set()
        
        # Description
        tk.Label(dialog, text="Description:", bg='#2b2b2b', fg='white').pack(pady=5)
        desc_entry = tk.Entry(dialog, bg='#404040', fg='white')
        desc_entry.pack(pady=5)
        desc_entry.insert(0, "Temporary timer")
        
        # Minutes
        tk.Label(dialog, text="Minutes:", bg='#2b2b2b', fg='white').pack(pady=5)
        minutes_entry = tk.Entry(dialog, bg='#404040', fg='white')
        minutes_entry.pack(pady=5)
        minutes_entry.insert(0, "5")
        
        # Seconds
        tk.Label(dialog, text="Seconds:", bg='#2b2b2b', fg='white').pack(pady=5)
        seconds_entry = tk.Entry(dialog, bg='#404040', fg='white')
        seconds_entry.pack(pady=5)
        seconds_entry.insert(0, "0")
        
        def create_temp_timer():
            try:
                desc = desc_entry.get() or "Temporary timer"
                minutes = int(minutes_entry.get() or 0)
                seconds = int(seconds_entry.get() or 0)
                
                if minutes < 0 or seconds < 0:
                    raise ValueError("Values cannot be negative")
                
                if minutes == 0 and seconds == 0:
                    raise ValueError("Timer must have at least 1 second")
                
                # Create a temporary timer
                temp_timer = Timer(desc, 0, minutes, seconds, is_temporary=True)
                temp_timer.on_finish_callback = self.timer_finished
                self.timers.append(temp_timer)
                
                # Recreate interface to include new timer
                self.refresh_timer_window()
                
                dialog.destroy()
                
            except ValueError as e:
                messagebox.showerror("Error", f"Invalid values: {e}")
        
        tk.Button(dialog, text="Create", bg='#404040', fg='white', 
                 command=create_temp_timer).pack(pady=10)
    
    def refresh_timer_window(self):
        """Refreshes timer display without losing running states"""
        # Save main frame
        main_frame = self.timer_window.winfo_children()[0]
        
        # Delete only old timer widgets and + button
        for child in main_frame.winfo_children():
            child.destroy()
        
        # Recreate all timer widgets
        self.timer_widgets = []
        for i, timer in enumerate(self.timers):
            self.create_timer_widget(main_frame, timer, i)
        
        # Recreate green + button
        add_temp_button = tk.Canvas(main_frame, width=40, height=40, bg='pink', highlightthickness=0)
        add_temp_button.pack(pady=10)
        
        add_temp_button.create_oval(2, 2, 38, 38, fill='green', outline='green')
        add_temp_button.create_line(20, 10, 20, 30, fill='white', width=3)
        add_temp_button.create_line(10, 20, 30, 20, fill='white', width=3)
        
        add_temp_button.bind("<Button-1>", lambda e: self.add_temporary_timer())
    
    def create_timer_widget(self, parent, timer, index):
        frame = tk.Frame(parent, bg='black')
        frame.pack(fill=tk.X, pady=5)
        
        # Title (with indication if temporary)
        title_text = timer.title + (" (temp)" if timer.is_temporary else "")
        title_label = tk.Label(frame, text=title_text, font=("Arial", 12, "bold"),
                              bg='black', fg='white')
        title_label.pack()
        
        # Frame for time and buttons
        control_frame = tk.Frame(frame, bg='black')
        control_frame.pack()
        
        # Start/stop button (round with square or circle inside)
        control_button = tk.Canvas(control_frame, width=30, height=30, bg='black', highlightthickness=0)
        control_button.pack(side=tk.LEFT, padx=5)
        
        # Initialize button visual state correctly according to timer state
        self.update_control_button_visual(control_button, timer)
        
        # Time label
        time_label = tk.Label(control_frame, text=timer.get_time_string(),
                             font=("Arial", 16), bg='black', fg='white')
        time_label.pack(side=tk.LEFT, padx=10)
        
        # Reset button (gray circle)
        reset_button = tk.Canvas(control_frame, width=25, height=25, bg='black', highlightthickness=0)
        reset_button.pack(side=tk.LEFT, padx=5)
        
        # Draw gray circle for reset
        reset_button.create_oval(2, 2, 23, 23, fill='gray', outline='gray', tags='reset_shape')
        
        def toggle_timer():
            if timer.is_running:
                timer.stop()
                # Update visually
                self.update_control_button_visual(control_button, timer)
            else:
                if timer.remaining_seconds > 0:
                    timer.start()
                    # Update visually
                    self.update_control_button_visual(control_button, timer)
                else:
                    # Reset if timer is finished
                    timer.reset()
                    self.update_control_button_visual(control_button, timer)
        
        def reset_timer():
            timer.stop()
            timer.reset()
            # Update visually
            self.update_control_button_visual(control_button, timer)
        
        reset_button.bind("<Button-1>", lambda e: reset_timer())
        control_button.bind("<Button-1>", lambda e: toggle_timer())
        
        self.timer_widgets.append({
            'timer': timer,
            'control_button': control_button,
            'time_label': time_label,
            'frame': frame,
            'reset_button': reset_button
        })
    
    def update_control_button_visual(self, control_button, timer):
        """Updates visual appearance of control button according to timer state"""
        control_button.delete('button_shape')
        control_button.delete('inner_shape')
        
        if timer.is_running:
            # Red circle with red square inside (running)
            control_button.create_oval(2, 2, 28, 28, fill='red', outline='red', tags='button_shape')
            control_button.create_rectangle(8, 8, 22, 22, fill='darkred', outline='darkred', tags='inner_shape')
        else:
            # Green circle with green circle inside (stopped)
            control_button.create_oval(2, 2, 28, 28, fill='green', outline='green', tags='button_shape')
            control_button.create_oval(8, 8, 22, 22, fill='darkgreen', outline='darkgreen', tags='inner_shape')
    
    def update_timers_display(self):
        # Check that window still exists
        if not self.timer_window:
            return
            
        try:
            for widget_info in self.timer_widgets:
                timer = widget_info['timer']
                control_button = widget_info['control_button']
                time_label = widget_info['time_label']
                
                # Check that widgets still exist
                if not time_label.winfo_exists():
                    continue
                
                # Update time display
                time_label.config(text=timer.get_time_string())
                
                # Update control button appearance
                if control_button.winfo_exists():
                    self.update_control_button_visual(control_button, timer)
                
                # Change time color according to state
                if timer.remaining_seconds == 0:
                    time_label.config(fg='red')
                elif timer.is_running:
                    time_label.config(fg='yellow')
                else:
                    time_label.config(fg='white')
                
                # Check if timer is finished
                if timer.remaining_seconds == 0 and not timer.is_running:
                    # Red flash
                    self.flash_timer(widget_info)
            
            # Schedule next update only if window exists
            if self.timer_window and self.timer_window.winfo_exists():
                self.update_job = self.timer_window.after(100, self.update_timers_display)
        except tk.TclError:
            # Window was closed, stop updates
            self.update_job = None
    
    def flash_timer(self, widget_info):
        """Flash specific timer in red"""
        frame = widget_info['frame']
        original_bg = frame.cget('bg')
        
        def flash_red():
            frame.config(bg='red')
            self.timer_window.after(500, lambda: frame.config(bg=original_bg))
        
        flash_red()
    
    def close_app(self):
        # Stop all timers
        for timer in self.timers:
            timer.stop()
        
        # Cancel update
        if self.update_job:
            self.timer_window.after_cancel(self.update_job)
        
        # Close window
        if self.timer_window:
            self.timer_window.quit()
            self.timer_window.destroy()

    def timer_finished(self, finished_timer):
        # NEW: Flash ENTIRE window in red for 2 seconds
        def flash_window_red():
            original_bg = self.timer_window.cget('bg')
            self.timer_window.configure(bg='red')
            self.timer_window.wm_attributes('-transparentcolor', 'red')  # Make red opaque temporarily
            self.timer_window.after(2000, lambda: (
                self.timer_window.configure(bg='pink'),
                self.timer_window.wm_attributes('-transparentcolor', 'pink')
            ))

        # If it's a temporary timer, delete it
        if finished_timer.is_temporary:
            # Find timer index in list
            timer_index = -1
            for i, timer in enumerate(self.timers):
                if timer == finished_timer:
                    timer_index = i
                    break
            
            if timer_index >= 0:
                # Remove timer from list
                self.timers.pop(timer_index)
                # Refresh display
                self.refresh_timer_window()
        else:
            # For permanent timers, reset to their base value
            finished_timer.reset()

        # Call visual effect (flash entire window in red)
        self.timer_window.after(0, flash_window_red)

if __name__ == "__main__":
    app = MultiTimerApp()