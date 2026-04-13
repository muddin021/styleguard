import {
  AreaChart, Area, XAxis, YAxis, CartesianGrid,
  Tooltip, ResponsiveContainer, BarChart, Bar, Legend
} from 'recharts'
import styles from './RiskChart.module.css'

const CustomTooltip = ({ active, payload, label }) => {
  if (!active || !payload?.length) return null
  return (
    <div className={styles.tooltip}>
      <div className={styles.ttLabel}>{label}</div>
      {payload.map(p => (
        <div key={p.name} className={styles.ttRow}>
          <span style={{ color: p.color }}>{p.name}</span>
          <span className={styles.ttVal}>{p.value}</span>
        </div>
      ))}
    </div>
  )
}

export function TrafficChart({ data }) {
  return (
    <div className={styles.chartWrap}>
      <div className={styles.chartTitle}>Threat Volume · 24h</div>
      <ResponsiveContainer width="100%" height={180}>
        <AreaChart data={data} margin={{ top: 10, right: 10, left: -20, bottom: 0 }}>
          <defs>
            <linearGradient id="threatGrad" x1="0" y1="0" x2="0" y2="1">
              <stop offset="5%"  stopColor="#ff4d6d" stopOpacity={0.3} />
              <stop offset="95%" stopColor="#ff4d6d" stopOpacity={0} />
            </linearGradient>
            <linearGradient id="resolvedGrad" x1="0" y1="0" x2="0" y2="1">
              <stop offset="5%"  stopColor="#06d6a0" stopOpacity={0.2} />
              <stop offset="95%" stopColor="#06d6a0" stopOpacity={0} />
            </linearGradient>
          </defs>
          <CartesianGrid stroke="rgba(255,255,255,0.04)" strokeDasharray="3 3" />
          <XAxis dataKey="hour" tick={{ fill: '#6b6870', fontSize: 9, fontFamily: 'DM Mono' }} tickLine={false} axisLine={false} />
          <YAxis tick={{ fill: '#6b6870', fontSize: 9, fontFamily: 'DM Mono' }} tickLine={false} axisLine={false} />
          <Tooltip content={<CustomTooltip />} />
          <Area type="monotone" dataKey="threats"  name="Threats"  stroke="#ff4d6d" strokeWidth={1.5} fill="url(#threatGrad)" />
          <Area type="monotone" dataKey="resolved" name="Resolved" stroke="#06d6a0" strokeWidth={1.5} fill="url(#resolvedGrad)" />
        </AreaChart>
      </ResponsiveContainer>
    </div>
  )
}

export function BrandRiskChart({ data }) {
  const top = (data || []).slice(0, 8)
  return (
    <div className={styles.chartWrap}>
      <div className={styles.chartTitle}>Brand Risk Score · Top 8</div>
      <ResponsiveContainer width="100%" height={180}>
        <BarChart data={top} margin={{ top: 10, right: 10, left: -20, bottom: 0 }}>
          <CartesianGrid stroke="rgba(255,255,255,0.04)" strokeDasharray="3 3" vertical={false} />
          <XAxis dataKey="brand" tick={{ fill: '#6b6870', fontSize: 9, fontFamily: 'DM Mono' }} tickLine={false} axisLine={false} />
          <YAxis domain={[0, 100]} tick={{ fill: '#6b6870', fontSize: 9, fontFamily: 'DM Mono' }} tickLine={false} axisLine={false} />
          <Tooltip content={<CustomTooltip />} />
          <Bar dataKey="avg_score" name="Risk Score" radius={[2, 2, 0, 0]}
            fill="#e8c97e" fillOpacity={0.85} />
        </BarChart>
      </ResponsiveContainer>
    </div>
  )
}
