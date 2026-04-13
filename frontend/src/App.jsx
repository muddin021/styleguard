import { useEffect, useState } from 'react'
import { Shield, AlertTriangle, Globe, Tag, Download, RefreshCw } from 'lucide-react'
import StatCard from './components/StatCard'
import AlertFeed from './components/AlertFeed'
import ThreatTable from './components/ThreatTable'
import GeoMap from './components/GeoMap'
import { TrafficChart, BrandRiskChart } from './components/RiskChart'
import { fetchJSON } from './utils/api'
import styles from './App.module.css'

export default function App() {
  const [stats, setStats]     = useState(null)
  const [threats, setThreats] = useState([])
  const [traffic, setTraffic] = useState([])
  const [geo, setGeo]         = useState([])
  const [brandRisk, setBrandRisk] = useState([])
  const [loading, setLoading] = useState(true)
  const [lastRefresh, setLastRefresh] = useState(new Date())

  async function loadAll() {
    setLoading(true)
    try {
      const [s, t, tr, g, br] = await Promise.all([
        fetchJSON('/stats'),
        fetchJSON('/threats'),
        fetchJSON('/traffic'),
        fetchJSON('/geo'),
        fetchJSON('/brands/risk'),
      ])
      setStats(s)
      setThreats(t)
      setTraffic(tr)
      setGeo(g)
      setBrandRisk(br)
      setLastRefresh(new Date())
    } catch (e) {
      console.error('API error — is the backend running?', e)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => { loadAll() }, [])

  function handleExport() {
    window.open('/api/report/export', '_blank')
  }

  return (
    <div className={styles.app}>
      {/* Sidebar */}
      <aside className={styles.sidebar}>
        <div className={styles.logo}>
          <Shield size={20} strokeWidth={1.5} className={styles.logoIcon} />
          <span className={styles.logoText}>StyleGuard</span>
        </div>

        <nav className={styles.nav}>
          <span className={styles.navLabel}>Platform</span>
          {[
            { label: 'Dashboard', active: true },
            { label: 'Threat Feed' },
            { label: 'Domain Monitor' },
            { label: 'Brand Registry' },
            { label: 'Reports' },
          ].map(item => (
            <div key={item.label} className={`${styles.navItem} ${item.active ? styles.navActive : ''}`}>
              {item.label}
            </div>
          ))}
        </nav>

        <div className={styles.sidebarFooter}>
          <div className={styles.sidebarStat}>
            <span className={styles.sidebarStatLabel}>Brands Protected</span>
            <span className={styles.sidebarStatVal}>{stats?.brands_at_risk_count ?? '—'}</span>
          </div>
          <div className={styles.sidebarStat}>
            <span className={styles.sidebarStatLabel}>Avg Risk Score</span>
            <span className={styles.sidebarStatVal} style={{ color: 'var(--high)' }}>
              {stats?.avg_risk_score ?? '—'}
            </span>
          </div>
          <div className={styles.sidebarStat}>
            <span className={styles.sidebarStatLabel}>Resolved Today</span>
            <span className={styles.sidebarStatVal} style={{ color: 'var(--low)' }}>
              {stats?.resolved_today ?? '—'}
            </span>
          </div>
        </div>
      </aside>

      {/* Main */}
      <main className={styles.main}>
        {/* Top bar */}
        <header className={styles.topbar}>
          <div className={styles.topbarLeft}>
            <h1 className={styles.pageTitle}>Brand Intelligence Dashboard</h1>
            <span className={styles.timestamp}>
              Updated {lastRefresh.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit', second: '2-digit' })}
            </span>
          </div>
          <div className={styles.topbarActions}>
            <button className={styles.btn} onClick={loadAll} disabled={loading}>
              <RefreshCw size={13} className={loading ? styles.spinning : ''} />
              Refresh
            </button>
            <button className={`${styles.btn} ${styles.btnAccent}`} onClick={handleExport}>
              <Download size={13} />
              Export Report
            </button>
          </div>
        </header>

        <div className={styles.content}>
          {/* Stat row */}
          <div className={styles.statRow}>
            <StatCard
              label="Active Threats"
              value={stats?.active_threats ?? '…'}
              sub="Across all monitored brands"
              accent="critical"
              icon={AlertTriangle}
              pulse
            />
            <StatCard
              label="Critical Alerts"
              value={stats?.critical_alerts ?? '…'}
              sub="Requiring immediate action"
              accent="critical"
              icon={Shield}
            />
            <StatCard
              label="Domains Flagged"
              value={stats?.domains_flagged ?? '…'}
              sub="Lookalike & typosquat domains"
              icon={Globe}
            />
            <StatCard
              label="Listings Flagged"
              value={stats?.listings_flagged ?? '…'}
              sub="Counterfeit product listings"
              icon={Tag}
            />
          </div>

          {/* Charts row */}
          <div className={styles.chartsRow}>
            <div className={styles.chartFull}>
              <TrafficChart data={traffic} />
            </div>
            <div className={styles.chartFull}>
              <BrandRiskChart data={brandRisk} />
            </div>
          </div>

          {/* Middle row — map + feed */}
          <div className={styles.midRow}>
            <div className={styles.mapCol}>
              <GeoMap data={geo} />
            </div>
            <div className={styles.feedCol}>
              <AlertFeed />
            </div>
          </div>

          {/* Threat table */}
          <div className={styles.tableSection}>
            <div className={styles.sectionHeader}>
              <span className={styles.sectionTitle}>All Flagged Threats</span>
              <span className={styles.sectionCount}>{threats.length} records</span>
            </div>
            <ThreatTable threats={threats} />
          </div>
        </div>
      </main>
    </div>
  )
}
