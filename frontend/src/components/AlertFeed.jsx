import { useSSE } from '../hooks/useSSE'
import { formatTime } from '../utils/api'
import styles from './AlertFeed.module.css'

const TYPE_LABELS = {
  COUNTERFEIT_LISTING: 'Listing',
  LOOKALIKE_DOMAIN: 'Domain',
  SOCIAL_IMPERSONATION: 'Social',
  STOLEN_ASSETS: 'Assets',
}

export default function AlertFeed() {
  const { events, connected } = useSSE('/api/stream', 20)

  return (
    <div className={styles.feed}>
      <div className={styles.header}>
        <span className={styles.title}>Live Alert Feed</span>
        <span className={`${styles.status} ${connected ? styles.online : styles.offline}`}>
          <span className={styles.statusDot} />
          {connected ? 'LIVE' : 'CONNECTING...'}
        </span>
      </div>

      <div className={styles.list}>
        {events.length === 0 && (
          <div className={styles.empty}>Awaiting threats…</div>
        )}
        {events.map((e, i) => (
          <div
            key={e.id + i}
            className={`${styles.item} ${styles[`sev${e.severity}`]} ${i === 0 ? styles.fresh : ''}`}
          >
            <div className={styles.itemTop}>
              <span className={styles.brand} style={{ color: e.brand_color }}>
                {e.brand}
              </span>
              <span className={`badge badge-${e.severity}`}>{e.severity}</span>
            </div>
            <div className={styles.itemTitle}>{e.title}</div>
            <div className={styles.itemMeta}>
              <span className={styles.type}>{TYPE_LABELS[e.type] || e.type}</span>
              <span className={styles.dot2}>·</span>
              <span>{e.platform}</span>
              <span className={styles.dot2}>·</span>
              <span className={styles.time}>{formatTime(e.timestamp)}</span>
              <span className={styles.score} style={{
                color: e.score >= 80 ? 'var(--critical)' : e.score >= 60 ? 'var(--high)' : 'var(--medium)'
              }}>
                {Math.round(e.score)}
              </span>
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}
