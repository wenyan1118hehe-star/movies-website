import fs from 'fs'
import path from 'path'
import MovieList from './movie-list'

export default async function Home() {
  const filePath = path.join(process.cwd(), 'movies.json')
  const data = JSON.parse(fs.readFileSync(filePath, 'utf-8'))
  const movies = data.movies || []
  return (
    <>
      <header className="app-header">
        <div className="header-inner">
          <div className="app-title">电影<span>档案</span></div>
          <div id="searchWrapper" className="search-wrapper"></div>
        </div>
      </header>
      <main className="app-main">
        <MovieList movies={movies} />
      </main>
    </>
  )
}
