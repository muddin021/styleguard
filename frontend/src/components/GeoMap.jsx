import styles from './GeoMap.module.css'

// Simplified SVG world map projection (equirectangular)
function latLonToPercent(lat, lon) {
  const x = ((lon + 180) / 360) * 100
  const y = ((90 - lat) / 180) * 100
  return { x, y }
}

const SEV_COLOR = (weight) => {
  if (weight >= 30) return 'var(--critical)'
  if (weight >= 15) return 'var(--high)'
  if (weight >= 8)  return 'var(--medium)'
  return 'var(--low)'
}

export default function GeoMap({ data }) {
  return (
    <div className={styles.wrap}>
      <div className={styles.header}>
        <span className={styles.title}>Threat Origin Map</span>
        <div className={styles.legend}>
          <span style={{ color: 'var(--critical)' }}>● High</span>
          <span style={{ color: 'var(--high)' }}>● Med</span>
          <span style={{ color: 'var(--low)' }}>● Low</span>
        </div>
      </div>
      <div className={styles.mapContainer}>
        {/* SVG world map outline — simplified continents */}
        <svg viewBox="0 0 1000 500" className={styles.mapSvg} xmlns="http://www.w3.org/2000/svg">
          {/* Ocean background */}
          <rect width="1000" height="500" fill="transparent" />

          {/* Simplified continent outlines */}
          {/* North America */}
          <path d="M 100 60 L 280 55 L 290 100 L 270 160 L 240 200 L 210 220 L 185 260 L 160 280 L 140 270 L 120 240 L 100 200 L 80 160 L 85 110 Z"
            fill="rgba(255,255,255,0.04)" stroke="rgba(255,255,255,0.08)" strokeWidth="0.8" />
          {/* South America */}
          <path d="M 195 280 L 250 275 L 280 300 L 285 350 L 270 400 L 245 430 L 220 420 L 200 390 L 185 350 L 180 310 Z"
            fill="rgba(255,255,255,0.04)" stroke="rgba(255,255,255,0.08)" strokeWidth="0.8" />
          {/* Europe */}
          <path d="M 440 50 L 530 45 L 545 75 L 525 100 L 500 110 L 480 105 L 455 115 L 440 100 L 430 80 Z"
            fill="rgba(255,255,255,0.04)" stroke="rgba(255,255,255,0.08)" strokeWidth="0.8" />
          {/* Africa */}
          <path d="M 450 120 L 540 115 L 560 160 L 555 220 L 535 280 L 510 320 L 490 330 L 465 310 L 445 265 L 435 210 L 435 160 Z"
            fill="rgba(255,255,255,0.04)" stroke="rgba(255,255,255,0.08)" strokeWidth="0.8" />
          {/* Asia */}
          <path d="M 545 40 L 780 35 L 820 70 L 810 120 L 780 150 L 750 165 L 720 160 L 680 175 L 650 170 L 620 155 L 590 145 L 565 130 L 545 110 L 535 80 Z"
            fill="rgba(255,255,255,0.04)" stroke="rgba(255,255,255,0.08)" strokeWidth="0.8" />
          {/* Australia */}
          <path d="M 730 280 L 830 275 L 855 310 L 845 355 L 820 375 L 780 370 L 745 350 L 725 320 Z"
            fill="rgba(255,255,255,0.04)" stroke="rgba(255,255,255,0.08)" strokeWidth="0.8" />

          {/* Latitude/longitude grid */}
          {[30, 60, 90, 120, 150].map(x => (
            <line key={`v${x}`} x1={x * 1000/180} y1="0" x2={x * 1000/180} y2="500"
              stroke="rgba(255,255,255,0.03)" strokeWidth="0.5" />
          ))}
          {[125, 250, 375].map(y => (
            <line key={`h${y}`} x1="0" y1={y} x2="1000" y2={y}
              stroke="rgba(255,255,255,0.03)" strokeWidth="0.5" />
          ))}

          {/* Threat dots */}
          {(data || []).map((point, i) => {
            const { x, y } = latLonToPercent(point.lat, point.lon)
            const cx = (x / 100) * 1000
            const cy = (y / 100) * 500
            const r = Math.max(4, Math.min(18, point.threat_count / 5))
            const color = SEV_COLOR(point.weight)
            return (
              <g key={i}>
                <circle cx={cx} cy={cy} r={r * 2.5} fill={color} opacity="0.08" />
                <circle cx={cx} cy={cy} r={r} fill={color} opacity="0.7" />
                <circle cx={cx} cy={cy} r={r * 0.45} fill="white" opacity="0.9" />
              </g>
            )
          })}
        </svg>
      </div>

      {/* Country list */}
      <div className={styles.countryList}>
        {(data || [])
          .sort((a, b) => b.threat_count - a.threat_count)
          .slice(0, 5)
          .map((p, i) => (
            <div key={i} className={styles.countryRow}>
              <span className={styles.rank}>{String(i + 1).padStart(2, '0')}</span>
              <span className={styles.city}>{p.city}, {p.country}</span>
              <div className={styles.bar}>
                <div
                  className={styles.barFill}
                  style={{
                    width: `${(p.threat_count / 80) * 100}%`,
                    background: SEV_COLOR(p.weight)
                  }}
                />
              </div>
              <span className={styles.count}>{p.threat_count}</span>
            </div>
          ))}
      </div>
    </div>
  )
}
