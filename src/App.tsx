import { useState } from 'react'
import { motion } from 'framer-motion'
import { useKV } from '@github/spark/hooks'
import { Card } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Badge } from '@/components/ui/badge'
import { Progress } from '@/components/ui/progress'
import { Separator } from '@/components/ui/separator'
import { 
  Crosshair, 
  Lightning, 
  Shield, 
  Gauge, 
  Target,
  Sword,
  FireExtinguisher,
  Cpu,
  Eye,
  Timer
} from '@phosphor-icons/react'

interface Item {
  id: string
  name: string
  category: string
  score: number
  stats: {
    damage: number
    rpm: number
    magazine: number
    accuracy: number
    stability: number
    reload: number
  }
}

const items: Item[] = [
  {
    id: '1',
    name: 'Black Market AK-M',
    category: 'Assault Rifle',
    score: 500,
    stats: { damage: 17.0, rpm: 600, magazine: 40, accuracy: 85, stability: 72, reload: 2.5 }
  },
  {
    id: '2',
    name: 'M700 Carbon',
    category: 'Sniper Rifle',
    score: 500,
    stats: { damage: 124.2, rpm: 54, magazine: 5, accuracy: 98, stability: 95, reload: 3.2 }
  },
  {
    id: '3',
    name: 'Vector SBR .45 ACP',
    category: 'SMG',
    score: 500,
    stats: { damage: 14.5, rpm: 1200, magazine: 30, accuracy: 76, stability: 68, reload: 2.1 }
  },
  {
    id: '4',
    name: 'Black Market RPK-M E',
    category: 'LMG',
    score: 500,
    stats: { damage: 18.2, rpm: 650, magazine: 100, accuracy: 80, stability: 70, reload: 5.5 }
  },
  {
    id: '5',
    name: 'Tactical Super 90 SBS',
    category: 'Shotgun',
    score: 500,
    stats: { damage: 89.4, rpm: 180, magazine: 8, accuracy: 65, stability: 58, reload: 4.2 }
  }
]

function App() {
  const [selectedItem, setSelectedItem] = useKV<string>('selected-item', items[0].id)
  const [playerScore] = useState(500)
  const [activeOptions, setActiveOptions] = useKV<string[]>('active-options', [])

  const currentItem = items.find(item => item.id === selectedItem) || items[0]

  const toggleOption = (option: string) => {
    setActiveOptions((current) => {
      const opts = current || []
      return opts.includes(option)
        ? opts.filter(o => o !== option)
        : [...opts, option]
    })
  }

  return (
    <div className="min-h-screen bg-background text-foreground overflow-hidden">
      <div className="absolute inset-0 bg-gradient-to-br from-background via-background to-card opacity-80" />
      
      <div className="relative z-10 min-h-screen p-4 md:p-8 flex items-center justify-center perspective-container">
        <div className="w-full max-w-7xl transform-3d">
          
          <motion.div
            initial={{ opacity: 0, y: -50 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6 }}
            className="text-center mb-8 md:mb-12"
            style={{ transform: 'rotateX(5deg) translateZ(80px)' }}
          >
            <h1 className="text-4xl md:text-5xl font-bold tracking-tight text-primary drop-shadow-[0_0_20px_rgba(0,200,255,0.6)]">
              HOLOGRAPHIC INTERFACE
            </h1>
            <p className="text-xs md:text-sm text-muted-foreground uppercase tracking-widest mt-2">
              Augmented Reality System v2.0
            </p>
          </motion.div>

          <div className="grid grid-cols-1 lg:grid-cols-3 gap-6 md:gap-8">
            
            <motion.div
              initial={{ opacity: 0, x: -100 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ duration: 0.6, delay: 0.2 }}
              className="lg:col-span-2 space-y-6 panel-left"
            >
              <Card className="holographic-panel p-6 border-2 border-primary/30">
                <div className="flex items-center justify-between mb-6">
                  <div className="flex items-center gap-3">
                    <Sword className="w-6 h-6 text-primary" weight="duotone" />
                    <h2 className="text-2xl font-semibold tracking-tight">LOADOUT SELECTION</h2>
                  </div>
                  <Badge variant="outline" className="bg-accent/20 text-accent border-accent">
                    <Lightning className="w-4 h-4 mr-1" weight="fill" />
                    SCORE: {playerScore}
                  </Badge>
                </div>

                <div className="space-y-3">
                  {items.map((item, index) => (
                    <motion.div
                      key={item.id}
                      initial={{ opacity: 0, x: -50 }}
                      animate={{ opacity: 1, x: 0 }}
                      transition={{ duration: 0.4, delay: 0.1 * index }}
                    >
                      <Card
                        className={`p-4 cursor-pointer transition-all duration-200 border-2 ${
                          selectedItem === item.id
                            ? 'border-accent bg-accent/10 shadow-[0_0_30px_rgba(255,150,90,0.4)]'
                            : 'border-primary/20 hover:border-primary/60 hover:shadow-[0_0_20px_rgba(0,200,255,0.3)]'
                        }`}
                        onClick={() => setSelectedItem(item.id)}
                      >
                        <div className="flex items-center justify-between">
                          <div className="flex-1">
                            <div className="flex items-center gap-3 mb-2">
                              <div className="w-2 h-2 rounded-full bg-primary animate-pulse" />
                              <h3 className="text-lg font-semibold">{item.name}</h3>
                            </div>
                            <div className="flex items-center gap-6 text-sm text-muted-foreground">
                              <span className="flex items-center gap-1">
                                <Crosshair className="w-4 h-4" />
                                DMG: <span className="text-foreground font-semibold">{item.stats.damage}k</span>
                              </span>
                              <span className="flex items-center gap-1">
                                <Gauge className="w-4 h-4" />
                                RPM: <span className="text-foreground font-semibold">{item.stats.rpm}</span>
                              </span>
                              <span className="flex items-center gap-1">
                                <FireExtinguisher className="w-4 h-4" />
                                MAG: <span className="text-foreground font-semibold">{item.stats.magazine}</span>
                              </span>
                            </div>
                          </div>
                          <div className="text-right">
                            <Badge className="bg-primary/20 text-primary border-primary">
                              <Target className="w-3 h-3 mr-1" weight="fill" />
                              {item.score}
                            </Badge>
                          </div>
                        </div>
                      </Card>
                    </motion.div>
                  ))}
                </div>
              </Card>

              <Card className="holographic-panel p-6 border-2 border-primary/30">
                <div className="flex items-center gap-3 mb-4">
                  <Cpu className="w-6 h-6 text-primary" weight="duotone" />
                  <h2 className="text-xl font-semibold tracking-tight">SYSTEM OPTIONS</h2>
                </div>
                
                <div className="grid grid-cols-2 md:grid-cols-4 gap-3">
                  {['Mod', 'Compare', 'Deconstruct', 'Mark As'].map((option) => (
                    <Button
                      key={option}
                      variant={(activeOptions || []).includes(option) ? 'default' : 'outline'}
                      className={`transition-all duration-200 ${
                        (activeOptions || []).includes(option)
                          ? 'bg-accent hover:bg-accent/90 text-accent-foreground shadow-[0_0_20px_rgba(255,150,90,0.4)]'
                          : 'border-primary/30 hover:border-primary hover:shadow-[0_0_15px_rgba(0,200,255,0.3)]'
                      }`}
                      onClick={() => toggleOption(option)}
                    >
                      {option}
                    </Button>
                  ))}
                </div>
              </Card>
            </motion.div>

            <motion.div
              initial={{ opacity: 0, x: 100 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ duration: 0.6, delay: 0.4 }}
              className="space-y-6 panel-right"
            >
              <Card className="holographic-panel p-6 border-2 border-accent/30">
                <div className="text-center mb-6">
                  <h2 className="text-3xl font-bold mb-2">{currentItem.name}</h2>
                  <p className="text-sm text-muted-foreground uppercase tracking-wider">
                    {currentItem.category}
                  </p>
                  <Separator className="my-4 bg-primary/20" />
                  <div className="inline-block">
                    <Badge className="text-4xl font-bold py-2 px-6 bg-accent/20 text-accent border-accent">
                      {currentItem.stats.damage}k
                    </Badge>
                    <p className="text-xs text-muted-foreground mt-1">DAMAGE OUTPUT</p>
                  </div>
                </div>

                <div className="space-y-4">
                  <div>
                    <div className="flex items-center justify-between mb-2">
                      <span className="text-sm flex items-center gap-2">
                        <Target className="w-4 h-4 text-primary" />
                        Accuracy
                      </span>
                      <span className="text-sm font-semibold">{currentItem.stats.accuracy}%</span>
                    </div>
                    <Progress value={currentItem.stats.accuracy} className="h-2" />
                  </div>

                  <div>
                    <div className="flex items-center justify-between mb-2">
                      <span className="text-sm flex items-center gap-2">
                        <Shield className="w-4 h-4 text-primary" />
                        Stability
                      </span>
                      <span className="text-sm font-semibold">{currentItem.stats.stability}%</span>
                    </div>
                    <Progress value={currentItem.stats.stability} className="h-2" />
                  </div>

                  <Separator className="bg-primary/20" />

                  <div className="grid grid-cols-2 gap-4 text-sm">
                    <div>
                      <p className="text-muted-foreground flex items-center gap-1 mb-1">
                        <Timer className="w-4 h-4" />
                        Reload Time
                      </p>
                      <p className="text-lg font-semibold">{currentItem.stats.reload}s</p>
                    </div>
                    <div>
                      <p className="text-muted-foreground flex items-center gap-1 mb-1">
                        <Gauge className="w-4 h-4" />
                        Fire Rate
                      </p>
                      <p className="text-lg font-semibold">{currentItem.stats.rpm} RPM</p>
                    </div>
                  </div>
                </div>
              </Card>

              <Card className="holographic-panel p-6 border-2 border-primary/30">
                <div className="flex items-center gap-3 mb-4">
                  <Eye className="w-6 h-6 text-primary" weight="duotone" />
                  <h2 className="text-xl font-semibold tracking-tight">QUICK STATS</h2>
                </div>
                
                <div className="grid grid-cols-2 gap-4">
                  <div className="text-center p-3 bg-secondary/50 rounded border border-primary/20">
                    <p className="text-2xl font-bold text-primary">{currentItem.stats.magazine}</p>
                    <p className="text-xs text-muted-foreground uppercase">Magazine</p>
                  </div>
                  <div className="text-center p-3 bg-secondary/50 rounded border border-primary/20">
                    <p className="text-2xl font-bold text-primary">{currentItem.stats.rpm}</p>
                    <p className="text-xs text-muted-foreground uppercase">RPM</p>
                  </div>
                </div>
              </Card>
            </motion.div>
          </div>
        </div>
      </div>
    </div>
  )
}

export default App