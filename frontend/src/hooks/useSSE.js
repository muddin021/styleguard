import { useEffect, useState, useRef } from 'react'

export function useSSE(url, maxEvents = 30) {
  const [events, setEvents] = useState([])
  const [connected, setConnected] = useState(false)
  const esRef = useRef(null)

  useEffect(() => {
    const es = new EventSource(url)
    esRef.current = es

    es.onopen = () => setConnected(true)

    es.onmessage = (e) => {
      try {
        const data = JSON.parse(e.data)
        setEvents(prev => [data, ...prev].slice(0, maxEvents))
      } catch {}
    }

    es.onerror = () => setConnected(false)

    return () => { es.close(); setConnected(false) }
  }, [url])

  return { events, connected }
}
