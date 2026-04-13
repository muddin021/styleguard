import styles from './StatCard.module.css'

export default function StatCard({ label, value, sub, accent, icon: Icon, pulse }) {
  return (
    <div className={`${styles.card} ${accent ? styles[accent] : ''}`}>
      <div className={styles.top}>
        <span className={styles.label}>{label}</span>
        {Icon && <Icon size={14} className={styles.icon} />}
      </div>
      <div className={styles.value}>
        {pulse && <span className={styles.dot} />}
        {value}
      </div>
      {sub && <div className={styles.sub}>{sub}</div>}
    </div>
  )
}
