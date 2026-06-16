'use client'

import { useState, useMemo } from 'react'
import Link from 'next/link'

function StarIcon() {
  return (
    <svg viewBox="0 0 24 24" fill="#f1c40f" stroke="none" width="16" height="16">
      <polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2" />
    </svg>
  )
}

export default function MovieList({ movies }) {
  const [query, setQuery] = useState('')

  const filtered = useMemo(() => {
    if (!query.trim()) return movies
    const kw = query.trim().toLowerCase()
    return movies.filter(m => {
      if (m.title.toLowerCase().includes(kw)) return true
      if (m.director?.name?.toLowerCase().includes(kw)) return true
      if (m.genre?.some(g => g.toLowerCase().includes(kw))) return true
      return false
    })
  }, [query, movies])

  return (
    <>
      <div style={{ maxWidth: 1200, margin: '0 auto', padding: '2rem 2rem 0' }}>
        <div style={{ position: 'relative', maxWidth: 480 }}>
          <svg style={{ position: 'absolute', left: 14, top: '50%', transform: 'translateY(-50%)', width: 18, height: 18, color: '#5a6072' }} viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round">
            <circle cx="11" cy="11" r="8" /><line x1="21" y1="21" x2="16.65" y2="16.65" />
          </svg>
          <input
            className="search-input"
            type="text"
            placeholder="搜索片名、导演、类型…"
            value={query}
            onChange={e => setQuery(e.target.value)}
            autoComplete="off"
          />
        </div>
        <div className="stats" style={{ textAlign: 'right', fontSize: '0.8rem', color: '#5a6072', marginTop: '0.5rem' }}>
          {filtered.length} 部电影
        </div>
      </div>

      <div className="app-main" style={{ paddingTop: '1.5rem' }}>
        {filtered.length === 0 ? (
          <div className="empty-state">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.5" width="48" height="48">
              <circle cx="11" cy="11" r="8" /><line x1="21" y1="21" x2="16.65" y2="16.65" />
            </svg>
            <p>没有找到匹配的电影</p>
          </div>
        ) : (
          <div className="movie-grid">
            {filtered.map((m, i) => (
              <Link key={i} href={`/movies/${i}`} className="movie-card">
                <div className="movie-title">{m.title}</div>
                <div className="movie-meta">
                  <span className="movie-rating">
                    <StarIcon /> {m.rating}
                  </span>
                  <span className="movie-year">{m.year}</span>
                </div>
                <div className="movie-genres">
                  {(m.genre || []).map((g, gi) => (
                    <span key={gi} className="genre-tag">{g}</span>
                  ))}
                </div>
              </Link>
            ))}
          </div>
        )}
      </div>
    </>
  )
}
