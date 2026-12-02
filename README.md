# Holographic AR Interface

A holographic-themed augmented reality loadout interface built with Vite, React, and TypeScript. It ships with a Shadcn/Radix UI component library and a Python/tkinter replica that mirrors the same interface.

## Features

- 3D-transformed holographic panels with cyan/orange glow styling
- Loadout selection across assault rifles, sniper rifles, SMGs, LMGs, and shotguns
- Live stat visualization (damage, accuracy, stability, reload, fire rate, magazine)
- Toggleable system options (Mod, Compare, Deconstruct, Mark As)
- Responsive layout that stacks panels on smaller screens
- Python/tkinter desktop replica with the same data and color scheme

## Tech stack

- Vite 6 + React 19 + TypeScript 5.7
- Tailwind CSS 4 + tw-animate-css
- Radix UI / shadcn-ui components
- Framer Motion animations
- Phosphor Icons
- Python 3 + tkinter (desktop replica)

## Getting started

### Web app

```bash
npm install
npm run dev
```

The dev server starts on the port configured by Vite (default 5173).

### Production build

```bash
npm run build
npm run preview
```

### Linting

```bash
npm run lint
```

### Python desktop replica

```bash
python python_interface/holographic_interface.py
```

Requires Python 3 with tkinter (included with most standard distributions).

## Project structure

```
.
├── src/                 # React/TypeScript application
│   ├── App.tsx          # Main holographic interface
│   ├── components/ui/   # shadcn/Radix UI components
│   ├── hooks/           # React hooks
│   ├── lib/             # Utilities
│   └── styles/          # Theme and global styles
├── python_interface/    # tkinter replica of the interface
├── index.html           # Vite entry point
├── vite.config.ts       # Vite configuration
└── tsconfig.json        # TypeScript configuration
```

## License

See [LICENSE](./LICENSE). The Spark template resources are licensed under the MIT license (Copyright GitHub, Inc.).