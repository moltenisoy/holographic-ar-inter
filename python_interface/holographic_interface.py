#!/usr/bin/env python3
"""
Holographic AR Interface - Python GUI Version
An exact replica of the React/TypeScript holographic AR interface.
Uses tkinter for cross-platform compatibility.
"""

import tkinter as tk
from tkinter import ttk
from dataclasses import dataclass
from typing import List, Optional
import math


@dataclass
class ItemStats:
    """Statistics for a weapon item."""
    damage: float
    rpm: int
    magazine: int
    accuracy: int
    stability: int
    reload: float


@dataclass
class Item:
    """Weapon item data structure."""
    id: str
    name: str
    category: str
    score: int
    stats: ItemStats


# Weapon items data - matches the React version exactly
ITEMS: List[Item] = [
    Item(
        id='1',
        name='Black Market AK-M',
        category='Assault Rifle',
        score=500,
        stats=ItemStats(damage=17.0, rpm=600, magazine=40, accuracy=85, stability=72, reload=2.5)
    ),
    Item(
        id='2',
        name='M700 Carbon',
        category='Sniper Rifle',
        score=500,
        stats=ItemStats(damage=124.2, rpm=54, magazine=5, accuracy=98, stability=95, reload=3.2)
    ),
    Item(
        id='3',
        name='Vector SBR .45 ACP',
        category='SMG',
        score=500,
        stats=ItemStats(damage=14.5, rpm=1200, magazine=30, accuracy=76, stability=68, reload=2.1)
    ),
    Item(
        id='4',
        name='Black Market RPK-M E',
        category='LMG',
        score=500,
        stats=ItemStats(damage=18.2, rpm=650, magazine=100, accuracy=80, stability=70, reload=5.5)
    ),
    Item(
        id='5',
        name='Tactical Super 90 SBS',
        category='Shotgun',
        score=500,
        stats=ItemStats(damage=89.4, rpm=180, magazine=8, accuracy=65, stability=58, reload=4.2)
    ),
]


class HolographicColors:
    """Color scheme matching the holographic theme from CSS."""
    # Background colors
    BACKGROUND = '#141414'  # oklch(0.08 0 0)
    CARD_BG = '#1a2535'  # oklch(0.15 0.02 250)
    
    # Foreground colors
    FOREGROUND = '#7ab8e6'  # oklch(0.85 0.12 235) - blue-tinted white
    CARD_FOREGROUND = '#fafafa'  # oklch(0.98 0 0)
    MUTED_FOREGROUND = '#5a7a9a'  # oklch(0.55 0.05 235)
    
    # Primary (cyan blue)
    PRIMARY = '#00c8ff'  # oklch(0.65 0.19 235)
    PRIMARY_DARK = '#0088aa'
    
    # Accent (orange)
    ACCENT = '#ff9660'  # oklch(0.70 0.18 45)
    ACCENT_DARK = '#cc7040'
    
    # Secondary
    SECONDARY = '#2a2a2a'  # oklch(0.25 0 0)
    
    # Border
    BORDER = '#3a5a7a'  # oklch(0.30 0.08 235)
    
    # Glow colors
    PRIMARY_GLOW = '#00c8ff'
    ACCENT_GLOW = '#ff9660'


class HolographicInterface:
    """Main holographic interface application."""
    
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Holographic Interface")
        self.root.geometry("1400x900")
        self.root.configure(bg=HolographicColors.BACKGROUND)
        self.root.resizable(True, True)
        
        # State
        self.selected_item_id = ITEMS[0].id
        self.player_score = 500
        self.active_options: List[str] = []
        
        # Animation state
        self.glow_phase = 0
        self.item_cards: dict = {}
        self.option_buttons: dict = {}
        
        # Animation control
        self._animation_running = True
        
        # Setup UI
        self._setup_fonts()
        self._setup_styles()
        self._create_main_layout()
        self._start_animations()
        
        # Bind window close to stop animations
        self.root.protocol("WM_DELETE_WINDOW", self._on_close)
    
    def _setup_fonts(self):
        """Setup custom fonts."""
        # Using system fonts that approximate Rajdhani and Inter
        self.font_title = ('Helvetica', 32, 'bold')
        self.font_subtitle = ('Helvetica', 10)
        self.font_heading = ('Helvetica', 18, 'bold')
        self.font_subheading = ('Helvetica', 14, 'bold')
        self.font_normal = ('Helvetica', 11)
        self.font_small = ('Helvetica', 9)
        self.font_large_number = ('Helvetica', 28, 'bold')
    
    def _setup_styles(self):
        """Setup ttk styles."""
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # Progress bar style
        self.style.configure(
            "Holographic.Horizontal.TProgressbar",
            troughcolor=HolographicColors.SECONDARY,
            background=HolographicColors.PRIMARY,
            bordercolor=HolographicColors.BORDER,
            lightcolor=HolographicColors.PRIMARY,
            darkcolor=HolographicColors.PRIMARY_DARK
        )
    
    def _create_main_layout(self):
        """Create the main layout structure."""
        # Main container with padding
        self.main_frame = tk.Frame(
            self.root,
            bg=HolographicColors.BACKGROUND,
            padx=40,
            pady=30
        )
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title section
        self._create_title_section()
        
        # Content area with 2 columns
        self.content_frame = tk.Frame(
            self.main_frame,
            bg=HolographicColors.BACKGROUND
        )
        self.content_frame.pack(fill=tk.BOTH, expand=True, pady=(20, 0))
        
        # Configure grid columns with weights
        self.content_frame.columnconfigure(0, weight=2)
        self.content_frame.columnconfigure(1, weight=1)
        self.content_frame.rowconfigure(0, weight=1)
        
        # Left panel (loadout + options)
        self._create_left_panel()
        
        # Right panel (stats)
        self._create_right_panel()
    
    def _create_title_section(self):
        """Create the title section at the top."""
        title_frame = tk.Frame(self.main_frame, bg=HolographicColors.BACKGROUND)
        title_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Main title with glow effect simulation
        self.title_label = tk.Label(
            title_frame,
            text="HOLOGRAPHIC INTERFACE",
            font=self.font_title,
            fg=HolographicColors.PRIMARY,
            bg=HolographicColors.BACKGROUND
        )
        self.title_label.pack()
        
        # Subtitle
        subtitle_label = tk.Label(
            title_frame,
            text="AUGMENTED REALITY SYSTEM v2.0",
            font=self.font_subtitle,
            fg=HolographicColors.MUTED_FOREGROUND,
            bg=HolographicColors.BACKGROUND
        )
        subtitle_label.pack(pady=(5, 0))
    
    def _create_left_panel(self):
        """Create the left panel with loadout and options."""
        left_frame = tk.Frame(
            self.content_frame,
            bg=HolographicColors.BACKGROUND
        )
        left_frame.grid(row=0, column=0, sticky='nsew', padx=(0, 15))
        left_frame.rowconfigure(0, weight=3)
        left_frame.rowconfigure(1, weight=1)
        left_frame.columnconfigure(0, weight=1)
        
        # Loadout selection panel
        self._create_loadout_panel(left_frame)
        
        # System options panel
        self._create_options_panel(left_frame)
    
    def _create_loadout_panel(self, parent):
        """Create the loadout selection panel."""
        # Panel frame with border
        panel = self._create_holographic_panel(parent, row=0)
        
        # Header
        header_frame = tk.Frame(panel, bg=HolographicColors.CARD_BG)
        header_frame.pack(fill=tk.X, pady=(0, 15))
        
        # Icon and title
        title_frame = tk.Frame(header_frame, bg=HolographicColors.CARD_BG)
        title_frame.pack(side=tk.LEFT)
        
        icon_label = tk.Label(
            title_frame,
            text="⚔",
            font=('Helvetica', 20),
            fg=HolographicColors.PRIMARY,
            bg=HolographicColors.CARD_BG
        )
        icon_label.pack(side=tk.LEFT, padx=(0, 10))
        
        title_label = tk.Label(
            title_frame,
            text="LOADOUT SELECTION",
            font=self.font_heading,
            fg=HolographicColors.CARD_FOREGROUND,
            bg=HolographicColors.CARD_BG
        )
        title_label.pack(side=tk.LEFT)
        
        # Score badge
        score_frame = tk.Frame(
            header_frame,
            bg=HolographicColors.ACCENT_DARK,
            padx=10,
            pady=5
        )
        score_frame.pack(side=tk.RIGHT)
        
        score_label = tk.Label(
            score_frame,
            text=f"⚡ SCORE: {self.player_score}",
            font=self.font_normal,
            fg=HolographicColors.ACCENT,
            bg=HolographicColors.ACCENT_DARK
        )
        score_label.pack()
        
        # Items list
        items_frame = tk.Frame(panel, bg=HolographicColors.CARD_BG)
        items_frame.pack(fill=tk.BOTH, expand=True)
        
        for item in ITEMS:
            self._create_item_card(items_frame, item)
    
    def _create_item_card(self, parent, item: Item):
        """Create an individual item card."""
        is_selected = item.id == self.selected_item_id
        
        # Card frame
        card = tk.Frame(
            parent,
            bg=HolographicColors.CARD_BG,
            highlightbackground=HolographicColors.ACCENT if is_selected else HolographicColors.BORDER,
            highlightthickness=2,
            padx=15,
            pady=12
        )
        card.pack(fill=tk.X, pady=5)
        
        # Store reference for updates
        self.item_cards[item.id] = card
        
        # Bind click event
        card.bind('<Button-1>', lambda e, i=item: self._select_item(i))
        
        # Content frame
        content = tk.Frame(card, bg=HolographicColors.CARD_BG)
        content.pack(fill=tk.X)
        content.bind('<Button-1>', lambda e, i=item: self._select_item(i))
        
        # Left side - name and stats
        left = tk.Frame(content, bg=HolographicColors.CARD_BG)
        left.pack(side=tk.LEFT, fill=tk.X, expand=True)
        left.bind('<Button-1>', lambda e, i=item: self._select_item(i))
        
        # Name row with indicator dot
        name_frame = tk.Frame(left, bg=HolographicColors.CARD_BG)
        name_frame.pack(fill=tk.X, anchor='w')
        name_frame.bind('<Button-1>', lambda e, i=item: self._select_item(i))
        
        dot = tk.Label(
            name_frame,
            text="●",
            font=('Helvetica', 8),
            fg=HolographicColors.PRIMARY,
            bg=HolographicColors.CARD_BG
        )
        dot.pack(side=tk.LEFT, padx=(0, 8))
        dot.bind('<Button-1>', lambda e, i=item: self._select_item(i))
        
        name_label = tk.Label(
            name_frame,
            text=item.name,
            font=self.font_subheading,
            fg=HolographicColors.CARD_FOREGROUND,
            bg=HolographicColors.CARD_BG
        )
        name_label.pack(side=tk.LEFT)
        name_label.bind('<Button-1>', lambda e, i=item: self._select_item(i))
        
        # Stats row
        stats_frame = tk.Frame(left, bg=HolographicColors.CARD_BG)
        stats_frame.pack(fill=tk.X, anchor='w', pady=(5, 0))
        stats_frame.bind('<Button-1>', lambda e, i=item: self._select_item(i))
        
        # DMG stat
        dmg_label = tk.Label(
            stats_frame,
            text=f"⊕ DMG: {item.stats.damage}k",
            font=self.font_small,
            fg=HolographicColors.MUTED_FOREGROUND,
            bg=HolographicColors.CARD_BG
        )
        dmg_label.pack(side=tk.LEFT, padx=(0, 20))
        dmg_label.bind('<Button-1>', lambda e, i=item: self._select_item(i))
        
        # RPM stat
        rpm_label = tk.Label(
            stats_frame,
            text=f"◎ RPM: {item.stats.rpm}",
            font=self.font_small,
            fg=HolographicColors.MUTED_FOREGROUND,
            bg=HolographicColors.CARD_BG
        )
        rpm_label.pack(side=tk.LEFT, padx=(0, 20))
        rpm_label.bind('<Button-1>', lambda e, i=item: self._select_item(i))
        
        # MAG stat
        mag_label = tk.Label(
            stats_frame,
            text=f"▣ MAG: {item.stats.magazine}",
            font=self.font_small,
            fg=HolographicColors.MUTED_FOREGROUND,
            bg=HolographicColors.CARD_BG
        )
        mag_label.pack(side=tk.LEFT)
        mag_label.bind('<Button-1>', lambda e, i=item: self._select_item(i))
        
        # Right side - score badge
        score_badge = tk.Frame(
            content,
            bg=HolographicColors.PRIMARY_DARK,
            padx=8,
            pady=4
        )
        score_badge.pack(side=tk.RIGHT)
        score_badge.bind('<Button-1>', lambda e, i=item: self._select_item(i))
        
        score_label = tk.Label(
            score_badge,
            text=f"◉ {item.score}",
            font=self.font_small,
            fg=HolographicColors.PRIMARY,
            bg=HolographicColors.PRIMARY_DARK
        )
        score_label.pack()
        score_label.bind('<Button-1>', lambda e, i=item: self._select_item(i))
        
        # Bind hover events
        self._bind_hover_events(card, item.id)
    
    def _bind_hover_events(self, widget, item_id):
        """Bind hover events to a widget and its children recursively."""
        def on_enter(e):
            if item_id != self.selected_item_id:
                widget.configure(highlightbackground=HolographicColors.PRIMARY)
        
        def on_leave(e):
            if item_id != self.selected_item_id:
                widget.configure(highlightbackground=HolographicColors.BORDER)
        
        def bind_recursive(w):
            """Recursively bind events to widget and all descendants."""
            w.bind('<Enter>', on_enter)
            w.bind('<Leave>', on_leave)
            for child in w.winfo_children():
                bind_recursive(child)
        
        bind_recursive(widget)
    
    def _select_item(self, item: Item):
        """Handle item selection."""
        old_id = self.selected_item_id
        self.selected_item_id = item.id
        
        # Update old card
        if old_id in self.item_cards:
            self.item_cards[old_id].configure(
                highlightbackground=HolographicColors.BORDER
            )
        
        # Update new card
        if item.id in self.item_cards:
            self.item_cards[item.id].configure(
                highlightbackground=HolographicColors.ACCENT
            )
        
        # Update stats panel
        self._update_stats_panel()
    
    def _create_options_panel(self, parent):
        """Create the system options panel."""
        panel = self._create_holographic_panel(parent, row=1)
        
        # Header
        header_frame = tk.Frame(panel, bg=HolographicColors.CARD_BG)
        header_frame.pack(fill=tk.X, pady=(0, 15))
        
        icon_label = tk.Label(
            header_frame,
            text="⬡",
            font=('Helvetica', 18),
            fg=HolographicColors.PRIMARY,
            bg=HolographicColors.CARD_BG
        )
        icon_label.pack(side=tk.LEFT, padx=(0, 10))
        
        title_label = tk.Label(
            header_frame,
            text="SYSTEM OPTIONS",
            font=self.font_subheading,
            fg=HolographicColors.CARD_FOREGROUND,
            bg=HolographicColors.CARD_BG
        )
        title_label.pack(side=tk.LEFT)
        
        # Options buttons
        buttons_frame = tk.Frame(panel, bg=HolographicColors.CARD_BG)
        buttons_frame.pack(fill=tk.X)
        
        options = ['Mod', 'Compare', 'Deconstruct', 'Mark As']
        
        for i, option in enumerate(options):
            btn = self._create_option_button(buttons_frame, option)
            btn.grid(row=0, column=i, padx=5, pady=5, sticky='ew')
            buttons_frame.columnconfigure(i, weight=1)
    
    def _create_option_button(self, parent, text: str) -> tk.Button:
        """Create an option toggle button."""
        is_active = text in self.active_options
        
        btn = tk.Button(
            parent,
            text=text,
            font=self.font_normal,
            fg=HolographicColors.ACCENT if is_active else HolographicColors.PRIMARY,
            bg=HolographicColors.ACCENT_DARK if is_active else HolographicColors.CARD_BG,
            activeforeground=HolographicColors.ACCENT,
            activebackground=HolographicColors.SECONDARY,
            highlightbackground=HolographicColors.PRIMARY if not is_active else HolographicColors.ACCENT,
            highlightthickness=1,
            bd=0,
            padx=15,
            pady=8,
            cursor='hand2',
            command=lambda t=text: self._toggle_option(t)
        )
        
        self.option_buttons[text] = btn
        
        # Hover effects
        def on_enter(e, b=btn, t=text):
            if t not in self.active_options:
                b.configure(bg=HolographicColors.SECONDARY)
        
        def on_leave(e, b=btn, t=text):
            if t not in self.active_options:
                b.configure(bg=HolographicColors.CARD_BG)
        
        btn.bind('<Enter>', on_enter)
        btn.bind('<Leave>', on_leave)
        
        return btn
    
    def _toggle_option(self, option: str):
        """Toggle an option button."""
        if option in self.active_options:
            self.active_options.remove(option)
            self.option_buttons[option].configure(
                bg=HolographicColors.CARD_BG,
                fg=HolographicColors.PRIMARY,
                highlightbackground=HolographicColors.PRIMARY
            )
        else:
            self.active_options.append(option)
            self.option_buttons[option].configure(
                bg=HolographicColors.ACCENT_DARK,
                fg=HolographicColors.ACCENT,
                highlightbackground=HolographicColors.ACCENT
            )
    
    def _create_right_panel(self):
        """Create the right panel with stats display."""
        right_frame = tk.Frame(
            self.content_frame,
            bg=HolographicColors.BACKGROUND
        )
        right_frame.grid(row=0, column=1, sticky='nsew', padx=(15, 0))
        right_frame.rowconfigure(0, weight=2)
        right_frame.rowconfigure(1, weight=1)
        right_frame.columnconfigure(0, weight=1)
        
        # Stats panel
        self._create_stats_panel(right_frame)
        
        # Quick stats panel
        self._create_quick_stats_panel(right_frame)
    
    def _create_stats_panel(self, parent):
        """Create the main stats display panel."""
        self.stats_panel = self._create_holographic_panel(
            parent, row=0,
            border_color=HolographicColors.ACCENT
        )
        
        self._populate_stats_panel()
    
    def _populate_stats_panel(self):
        """Populate the stats panel with current item data."""
        # Clear existing content
        for widget in self.stats_panel.winfo_children():
            widget.destroy()
        
        current_item = self._get_current_item()
        
        # Item name
        name_label = tk.Label(
            self.stats_panel,
            text=current_item.name,
            font=self.font_heading,
            fg=HolographicColors.CARD_FOREGROUND,
            bg=HolographicColors.CARD_BG
        )
        name_label.pack(pady=(0, 5))
        
        # Category
        category_label = tk.Label(
            self.stats_panel,
            text=current_item.category.upper(),
            font=self.font_small,
            fg=HolographicColors.MUTED_FOREGROUND,
            bg=HolographicColors.CARD_BG
        )
        category_label.pack()
        
        # Separator
        sep = tk.Frame(
            self.stats_panel,
            bg=HolographicColors.BORDER,
            height=1
        )
        sep.pack(fill=tk.X, pady=15)
        
        # Damage display
        damage_frame = tk.Frame(self.stats_panel, bg=HolographicColors.CARD_BG)
        damage_frame.pack(pady=(0, 10))
        
        damage_badge = tk.Frame(
            damage_frame,
            bg=HolographicColors.ACCENT_DARK,
            padx=20,
            pady=10
        )
        damage_badge.pack()
        
        damage_label = tk.Label(
            damage_badge,
            text=f"{current_item.stats.damage}k",
            font=self.font_large_number,
            fg=HolographicColors.ACCENT,
            bg=HolographicColors.ACCENT_DARK
        )
        damage_label.pack()
        
        damage_caption = tk.Label(
            self.stats_panel,
            text="DAMAGE OUTPUT",
            font=self.font_small,
            fg=HolographicColors.MUTED_FOREGROUND,
            bg=HolographicColors.CARD_BG
        )
        damage_caption.pack(pady=(5, 15))
        
        # Accuracy bar
        self._create_stat_bar(
            self.stats_panel,
            "◎ Accuracy",
            current_item.stats.accuracy
        )
        
        # Stability bar
        self._create_stat_bar(
            self.stats_panel,
            "⛊ Stability",
            current_item.stats.stability
        )
        
        # Separator
        sep2 = tk.Frame(
            self.stats_panel,
            bg=HolographicColors.BORDER,
            height=1
        )
        sep2.pack(fill=tk.X, pady=15)
        
        # Additional stats grid
        grid_frame = tk.Frame(self.stats_panel, bg=HolographicColors.CARD_BG)
        grid_frame.pack(fill=tk.X)
        grid_frame.columnconfigure(0, weight=1)
        grid_frame.columnconfigure(1, weight=1)
        
        # Reload time
        reload_frame = tk.Frame(grid_frame, bg=HolographicColors.CARD_BG)
        reload_frame.grid(row=0, column=0, sticky='w', padx=10)
        
        reload_label = tk.Label(
            reload_frame,
            text="⏱ Reload Time",
            font=self.font_small,
            fg=HolographicColors.MUTED_FOREGROUND,
            bg=HolographicColors.CARD_BG
        )
        reload_label.pack(anchor='w')
        
        reload_value = tk.Label(
            reload_frame,
            text=f"{current_item.stats.reload}s",
            font=self.font_subheading,
            fg=HolographicColors.CARD_FOREGROUND,
            bg=HolographicColors.CARD_BG
        )
        reload_value.pack(anchor='w')
        
        # Fire rate
        rpm_frame = tk.Frame(grid_frame, bg=HolographicColors.CARD_BG)
        rpm_frame.grid(row=0, column=1, sticky='w', padx=10)
        
        rpm_label = tk.Label(
            rpm_frame,
            text="◎ Fire Rate",
            font=self.font_small,
            fg=HolographicColors.MUTED_FOREGROUND,
            bg=HolographicColors.CARD_BG
        )
        rpm_label.pack(anchor='w')
        
        rpm_value = tk.Label(
            rpm_frame,
            text=f"{current_item.stats.rpm} RPM",
            font=self.font_subheading,
            fg=HolographicColors.CARD_FOREGROUND,
            bg=HolographicColors.CARD_BG
        )
        rpm_value.pack(anchor='w')
    
    def _create_stat_bar(self, parent, label: str, value: int):
        """Create a stat bar with label and progress."""
        frame = tk.Frame(parent, bg=HolographicColors.CARD_BG)
        frame.pack(fill=tk.X, pady=8)
        
        # Label row
        label_frame = tk.Frame(frame, bg=HolographicColors.CARD_BG)
        label_frame.pack(fill=tk.X)
        
        stat_label = tk.Label(
            label_frame,
            text=label,
            font=self.font_small,
            fg=HolographicColors.CARD_FOREGROUND,
            bg=HolographicColors.CARD_BG
        )
        stat_label.pack(side=tk.LEFT)
        
        value_label = tk.Label(
            label_frame,
            text=f"{value}%",
            font=self.font_small,
            fg=HolographicColors.CARD_FOREGROUND,
            bg=HolographicColors.CARD_BG
        )
        value_label.pack(side=tk.RIGHT)
        
        # Progress bar using canvas
        bar_height = 8
        bar_canvas = tk.Canvas(
            frame,
            height=bar_height,
            bg=HolographicColors.SECONDARY,
            highlightthickness=0
        )
        bar_canvas.pack(fill=tk.X, pady=(5, 0))
        
        # Draw progress after widget is rendered
        def draw_progress(event=None):
            width = bar_canvas.winfo_width()
            fill_width = (value / 100) * width
            bar_canvas.delete('all')
            bar_canvas.create_rectangle(
                0, 0, fill_width, bar_height,
                fill=HolographicColors.PRIMARY,
                outline=''
            )
        
        bar_canvas.bind('<Configure>', draw_progress)
    
    def _create_quick_stats_panel(self, parent):
        """Create the quick stats panel."""
        panel = self._create_holographic_panel(parent, row=1)
        
        # Header
        header_frame = tk.Frame(panel, bg=HolographicColors.CARD_BG)
        header_frame.pack(fill=tk.X, pady=(0, 15))
        
        icon_label = tk.Label(
            header_frame,
            text="👁",
            font=('Helvetica', 16),
            fg=HolographicColors.PRIMARY,
            bg=HolographicColors.CARD_BG
        )
        icon_label.pack(side=tk.LEFT, padx=(0, 10))
        
        title_label = tk.Label(
            header_frame,
            text="QUICK STATS",
            font=self.font_subheading,
            fg=HolographicColors.CARD_FOREGROUND,
            bg=HolographicColors.CARD_BG
        )
        title_label.pack(side=tk.LEFT)
        
        # Stats grid
        self.quick_stats_frame = tk.Frame(panel, bg=HolographicColors.CARD_BG)
        self.quick_stats_frame.pack(fill=tk.X)
        self.quick_stats_frame.columnconfigure(0, weight=1)
        self.quick_stats_frame.columnconfigure(1, weight=1)
        
        self._populate_quick_stats()
    
    def _populate_quick_stats(self):
        """Populate quick stats with current item data."""
        # Clear existing
        for widget in self.quick_stats_frame.winfo_children():
            widget.destroy()
        
        current_item = self._get_current_item()
        
        # Magazine stat
        mag_frame = tk.Frame(
            self.quick_stats_frame,
            bg=HolographicColors.SECONDARY,
            highlightbackground=HolographicColors.BORDER,
            highlightthickness=1,
            padx=15,
            pady=10
        )
        mag_frame.grid(row=0, column=0, padx=5, pady=5, sticky='ew')
        
        mag_value = tk.Label(
            mag_frame,
            text=str(current_item.stats.magazine),
            font=self.font_heading,
            fg=HolographicColors.PRIMARY,
            bg=HolographicColors.SECONDARY
        )
        mag_value.pack()
        
        mag_label = tk.Label(
            mag_frame,
            text="MAGAZINE",
            font=self.font_small,
            fg=HolographicColors.MUTED_FOREGROUND,
            bg=HolographicColors.SECONDARY
        )
        mag_label.pack()
        
        # RPM stat
        rpm_frame = tk.Frame(
            self.quick_stats_frame,
            bg=HolographicColors.SECONDARY,
            highlightbackground=HolographicColors.BORDER,
            highlightthickness=1,
            padx=15,
            pady=10
        )
        rpm_frame.grid(row=0, column=1, padx=5, pady=5, sticky='ew')
        
        rpm_value = tk.Label(
            rpm_frame,
            text=str(current_item.stats.rpm),
            font=self.font_heading,
            fg=HolographicColors.PRIMARY,
            bg=HolographicColors.SECONDARY
        )
        rpm_value.pack()
        
        rpm_label = tk.Label(
            rpm_frame,
            text="RPM",
            font=self.font_small,
            fg=HolographicColors.MUTED_FOREGROUND,
            bg=HolographicColors.SECONDARY
        )
        rpm_label.pack()
    
    def _update_stats_panel(self):
        """Update the stats panel when selection changes."""
        self._populate_stats_panel()
        self._populate_quick_stats()
    
    def _create_holographic_panel(
        self,
        parent,
        row: int,
        border_color: Optional[str] = None
    ) -> tk.Frame:
        """Create a holographic styled panel."""
        if border_color is None:
            border_color = HolographicColors.PRIMARY
        
        panel = tk.Frame(
            parent,
            bg=HolographicColors.CARD_BG,
            highlightbackground=border_color,
            highlightthickness=2,
            padx=20,
            pady=20
        )
        panel.grid(row=row, column=0, sticky='nsew', pady=10)
        
        return panel
    
    def _get_current_item(self) -> Item:
        """Get the currently selected item."""
        for item in ITEMS:
            if item.id == self.selected_item_id:
                return item
        return ITEMS[0]
    
    def _on_close(self):
        """Handle window close - stop animations and destroy window."""
        self._animation_running = False
        self.root.destroy()
    
    def _start_animations(self):
        """Start glow pulse animations."""
        self._animate_glow()
    
    def _animate_glow(self):
        """Animate the glow effect on the title."""
        if not self._animation_running:
            return
        
        self.glow_phase += 0.1
        
        # Calculate glow intensity (0.3 to 0.5)
        intensity = 0.3 + 0.2 * (math.sin(self.glow_phase) + 1) / 2
        
        # Update title color with varying intensity
        # This is a simplified version - full glow would require canvas
        r = int(0 + 200 * intensity)
        g = int(200 * intensity)
        b = int(255 * intensity)
        color = f'#{r:02x}{g:02x}{b:02x}'
        
        try:
            self.title_label.configure(fg=color)
        except tk.TclError:
            self._animation_running = False
            return  # Widget destroyed
        
        # Schedule next frame
        if self._animation_running:
            self.root.after(50, self._animate_glow)


def main():
    """Main entry point."""
    root = tk.Tk()
    
    # Set dark theme for the window
    root.option_add('*background', HolographicColors.BACKGROUND)
    root.option_add('*foreground', HolographicColors.FOREGROUND)
    
    app = HolographicInterface(root)
    root.mainloop()


if __name__ == '__main__':
    main()
