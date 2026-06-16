import fs from 'fs'
import path from 'path'
import Link from 'next/link'
import { notFound } from 'next/navigation'

export async function generateStaticParams() {
  const filePath = path.join(process.cwd(), 'movies.json')
  const data = JSON.parse(fs.readFileSync(filePath, 'utf-8'))
  const movies = data.movies || []
  return movies.map((_, i) => ({ id: String(i) }))
}

export default async function MovieDetail({ params }) {
  const { id } = await params
  const filePath = path.join(process.cwd(), 'movies.json')
  const data = JSON.parse(fs.readFileSync(filePath, 'utf-8'))
  const movies = data.movies || []
  const idx = parseInt(id, 10)
  if (isNaN(idx) || idx < 0 || idx >= movies.length) notFound()
  const m = movies[idx]

  const regions = Array.isArray(m.region) ? m.region.join(' / ') : m.region || ''
  const genres = Array.isArray(m.genre) ? m.genre.join(' / ') : m.genre || ''
  const durationStr = m.duration ? m.duration + ' 分钟' : ''
  const directorRegion = m.director?.region ? `（${m.director.region}）` : ''

  return (
    <main className="app-main">
      <div className="detail-view">
        <Link href="/" className="detail-back">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round">
            <line x1="19" y1="12" x2="5" y2="12" /><polyline points="12 19 5 12 12 5" />
          </svg>
          返回列表
        </Link>
        <div className="detail-header">
          <div className="detail-poster">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.2" width="64" height="64">
              <rect x="2" y="2" width="20" height="20" rx="2.18" />
              <line x1="8" y1="2" x2="8" y2="22" /><line x1="16" y1="2" x2="16" y2="22" />
              <line x1="2" y1="8" x2="22" y2="8" /><line x1="2" y1="16" x2="22" y2="16" />
            </svg>
          </div>
          <div className="detail-info">
            <h1>{m.title}</h1>
            <div className="sub-meta">
              <span className="rating-lg">★ {m.rating}</span>
              <span>{m.year}</span>
              <span>{m.director?.name}{directorRegion}</span>
              <span>{durationStr}</span>
            </div>
            <div className="detail-summary">{m.summary || '暂无简介'}</div>
            <div className="detail-grid">
              <div className="detail-item">
                <div className="label">导演</div>
                <div className="value">{m.director?.name || '未知'}</div>
              </div>
              <div className="detail-item">
                <div className="label">类型</div>
                <div className="value">{genres}</div>
              </div>
              <div className="detail-item">
                <div className="label">地区</div>
                <div className="value">{regions}</div>
              </div>
              <div className="detail-item">
                <div className="label">片长</div>
                <div className="value">{durationStr || '未知'}</div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </main>
  )
}
