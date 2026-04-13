import { useState } from 'react'
import { formatTime } from '../utils/api'
import styles from './ThreatTable.module.css'

const COLS = ['Brand', 'Threat', 'Type', 'Platform', 'Score', 'Status', 'Time']

const STATUS_STYLE = {
  ACTIVE: { color: 'var(--critical)', label: 'ACTIVE' },
  INVESTIGATING: { color: 'var(--medium)', label: 'INVEST.' },
  RESOLVED: { color: 'var(--low)', label: 'RESOLVED' },
}

const TYPE_SHORT = {
  COUNTERFEIT_LISTING: 'LISTING',
  LOOKALIKE_DOMAIN: 'DOMAIN',
  SOCIAL_IMPERSONATION: 'SOCIAL',
  STOLEN_ASSETS: 'ASSETS',
}

export default function ThreatTable({ threats }) {
  const [filter, setFilter] = useState('ALL')
  const [search, setSearch] = useState('')

  const filtered = (threats || []).filter(t => {
    if (filter !== 'ALL' && t.severity !== filter) return false
    if (search && !t.brand.toLowerCase().includes(search.toLowerCase()) &&
        !t.title.toLowerCase().includes(search.toLowerCase())) return false
    return true
  })

  return (
    <div className={styles.wrap}>
      <div className={styles.toolbar}>
        <div className={styles.filters}>
          {['ALL', 'CRITICAL', 'HIGH', 'MEDIUM', 'LOW'].map(f => (
            <button
              key={f}
              className={`${styles.filterBtn} ${filter === f ? styles.active : ''} ${f !== 'ALL' ? styles[`f${f}`] : ''}`}
              onClick={() => setFilter(f)}
            >
              {f}
            </button>
          ))}
        </div>
        <input
          className={styles.search}
          placeholder="Search brand or threat…"
          value={search}
          onChange={e => setSearch(e.target.value)}
        />
      </div>

      <div className={styles.tableWrap}>
        <table className={styles.table}>
          <thead>
            <tr>
              {COLS.map(c => <th key={c}>{c}</th>)}
            </tr>
          </thead>
          <tbody>
            {filtered.map(t => (
              <tr key={t.id} className={styles[`row${t.severity}`]}>
                <td>
                  <span className={styles.brandName} style={{ color: t.brand_color }}>
                    {t.brand}
                  </span>
                </td>
                <td className={styles.titleCell} title={t.title}>{t.title}</td>
                <td>
                  <span className={styles.typeTag}>
                    {TYPE_SHORT[t.type] || t.type}
                  </span>
                </td>
                <td className={styles.mono}>{t.platform}</td>
                <td>
                  <span className={styles.score} style={{
                    color: t.score >= 80 ? 'var(--critical)' : t.score >= 60 ? 'var(--high)' : t.score >= 35 ? 'var(--medium)' : 'var(--low)'
                  }}>
                    {Math.round(t.score)}
                  </span>
                </td>
                <td>
                  <span className={styles.status} style={{ color: STATUS_STYLE[t.status]?.color }}>
                    {STATUS_STYLE[t.status]?.label || t.status}
                  </span>
                </td>
                <td className={styles.mono + ' ' + styles.dim}>{formatTime(t.timestamp)}</td>
              </tr>
            ))}
          </tbody>
        </table>
        {filtered.length === 0 && (
          <div className={styles.empty}>No threats match filter</div>
        )}
      </div>
    </div>
  )
}
