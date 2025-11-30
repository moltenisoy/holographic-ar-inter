# Planning Guide

A futuristic holographic interface inspired by augmented reality gaming UIs, featuring a non-frontal 3D perspective with glowing effects, smooth animations, and interactive elements that respond to user input.

**Experience Qualities**: 
1. **Futuristic** - Cutting-edge visual design that evokes sci-fi holographic displays with depth and dimension
2. **Responsive** - Immediate visual feedback with color shifts, glows, and animations on every interaction
3. **Immersive** - 3D-transformed panels that create a sense of depth and spatial awareness beyond flat design

**Complexity Level**: Light Application (multiple features with basic state)
  - Multiple interactive menu panels with stats, options, and selections that demonstrate holographic UI patterns without requiring complex backend logic

## Essential Features

### Holographic Menu Panels
- **Functionality**: Display multiple angled panels with weapon/item stats, scores, and configuration options
- **Purpose**: Showcase the core holographic aesthetic with 3D-transformed containers
- **Trigger**: Renders on page load with staggered animation entrance
- **Progression**: Page loads → Panels animate in from angles → User can hover/click items → Color/glow effects trigger → Selection state updates
- **Success criteria**: Panels display at angles with proper perspective, glow effects visible, smooth entrance animations

### Interactive Item Cards
- **Functionality**: Clickable cards representing weapons/items with hover effects and selection states
- **Purpose**: Demonstrate responsive feedback in holographic UI pattern
- **Trigger**: Mouse hover or click on item card
- **Progression**: Cursor enters card → Border glow intensifies → Background shifts color → Click selects → Active state persists
- **Success criteria**: Immediate visual response on hover (<100ms), distinct selected state, smooth color transitions

### Stats Display System
- **Functionality**: Animated numeric displays with progress bars and metrics
- **Purpose**: Show typical AR interface data visualization patterns
- **Trigger**: Loads with component, updates on item selection
- **Progression**: Component mounts → Numbers count up → Bars fill → Item selected → Stats transition to new values
- **Success criteria**: Smooth number animations, bars animate fill, stats update when selections change

### Configuration Options
- **Functionality**: Toggle buttons and option selectors with holographic styling
- **Trigger**: User clicks toggle or option button
- **Progression**: User hovers option → Glow effect → User clicks → State toggles → Visual confirmation
- **Success criteria**: Clear on/off states, satisfying click feedback, consistent with holographic theme

## Edge Case Handling
- **No Selection**: Default first item selected, ensure stats always display valid data
- **Rapid Interactions**: Debounce animations to prevent stacking/flickering effects
- **Small Screens**: Reduce 3D transforms on mobile, stack panels vertically while maintaining theme
- **Reduced Motion**: Respect prefers-reduced-motion, use simpler transitions

## Design Direction
The design should feel cutting-edge and immersive like a heads-up display from a sci-fi game or AR interface - featuring strong 3D perspective transforms, glowing neon accents, semi-transparent panels with glass morphism effects, and a dark atmospheric background. The interface should balance rich visual effects with functional clarity.

## Color Selection
Custom palette - Deep space dark theme with vibrant neon accents for holographic effect

- **Primary Color**: Cyan/Blue Glow (oklch(0.65 0.19 235)) - Main holographic accent representing interactive elements and borders
- **Secondary Colors**: Deep Space Navy (oklch(0.15 0.02 250)) for panel backgrounds, Dark Charcoal (oklch(0.25 0 0)) for secondary panels
- **Accent Color**: Electric Orange (oklch(0.70 0.18 45)) for highlighting active selections and CTAs
- **Foreground/Background Pairings**: 
  - Background (Deep Black oklch(0.08 0 0)): Cyan Text (oklch(0.85 0.12 235)) - Ratio 9.2:1 ✓
  - Card (Navy oklch(0.15 0.02 250)): White Text (oklch(0.98 0 0)) - Ratio 11.5:1 ✓
  - Primary (Cyan oklch(0.65 0.19 235)): Black Text (oklch(0.08 0 0)) - Ratio 8.1:1 ✓
  - Accent (Orange oklch(0.70 0.18 45)): Black Text (oklch(0.08 0 0)) - Ratio 9.8:1 ✓

## Font Selection
Typography should feel technical and precise like military/gaming interfaces with clear readability at various sizes - using Rajdhani for headers (geometric, futuristic) and Inter for body text (clean, highly legible).

- **Typographic Hierarchy**: 
  - H1 (Main Title): Rajdhani Bold/32px/tight letter spacing (-0.5px)
  - H2 (Section Headers): Rajdhani SemiBold/24px/normal spacing
  - H3 (Card Titles): Rajdhani Medium/18px/normal spacing
  - Body (Stats/Info): Inter Regular/14px/relaxed line height (1.6)
  - Caption (Labels): Inter Medium/12px/uppercase/wide spacing (0.5px)

## Animations
Animations should feel futuristic and responsive - quick snappy transitions for interactions (100-200ms), smooth gliding movements for panels (300-400ms), and pulsing glow effects for ambient holographic feel.

- **Purposeful Meaning**: Glow pulses communicate "powered on" holographic state, slide-ins from angles reinforce 3D spatial model, color shifts indicate interactivity and state changes
- **Hierarchy of Movement**: Primary focus on selected item (strongest glow/scale), secondary on hovered items (medium glow), ambient on static panels (subtle pulse)

## Component Selection
- **Components**: Card for panel containers, Button for options/toggles, Progress for stat bars, Badge for score displays, Separator for dividing sections, Tabs for switching views
- **Customizations**: Heavy use of CSS transforms (rotateX, rotateY, translateZ) for 3D effect, custom glow effects using box-shadow and backdrop-filter, gradient borders, animated number counters (not in shadcn - custom component needed)
- **States**: 
  - Buttons: Rest (subtle glow), Hover (increased glow + scale 1.05), Active (color shift to accent), Disabled (reduced opacity + no glow)
  - Cards: Default (base glow), Hover (border intensifies), Selected (accent color border + stronger glow)
- **Icon Selection**: Phosphor icons for weapons/items (Sword, Gun, Shield), settings (Gear), stats (ChartBar, Target), actions (Check, X, CaretRight)
- **Spacing**: Consistent 16px (1rem) base gap, 24px between major sections, 8px within cards, 32px panel padding
- **Mobile**: Reduce perspective transforms to rotateX(5deg) only, stack panels vertically, enlarge touch targets to 48px minimum, simplify glow effects for performance
