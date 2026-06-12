import { useState } from 'react'
import SearchBar from './components/SearchBar'
import FilterBar from './components/FilterBar'
import PriceTable from './components/PriceTable'
import './App.css'

function App() {
  const [results, setResults] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)
  const [searched, setSearched] = useState('')
  const [filtro, setFiltro] = useState('todos')

  const handleSearch = async (query) => {
    setLoading(true)
    setError(null)
    setResults(null)
    setSearched(query)
    setFiltro('todos')
    try {
      const apiUrl = import.meta.env.VITE_API_URL || 'http://localhost:8000'
      const res = await fetch(`${apiUrl}/buscar?medicamento=${encodeURIComponent(query)}`)
      if (!res.ok) throw new Error('Erro ao buscar medicamento')
      const data = await res.json()
      setResults(data)
    } catch (err) {
      setError('Não foi possível conectar ao servidor. Verifique se o backend está rodando.')
    } finally {
      setLoading(false)
    }
  }

  const resultadosFiltrados = results
    ? (filtro === 'todos' ? results : results.filter((r) => r.tipo === filtro))
    : null

  const contagens = results
    ? {
        todos: results.length,
        generico: results.filter((r) => r.tipo === 'generico').length,
        referencia: results.filter((r) => r.tipo === 'referencia').length,
        similar: results.filter((r) => r.tipo === 'similar').length,
      }
    : {}

  return (
    <div className="app">
      <header className="app-header">
        <h1>💊 Compara Farmácias RJ</h1>
        <p>Compare preços nas principais farmácias do Rio de Janeiro</p>
      </header>
      <main className="app-main">
        <SearchBar onSearch={handleSearch} loading={loading} />
        {error && <div className="alert error">{error}</div>}
        {loading && (
          <div className="loading-box">
            <div className="spinner"></div>
            <span>Buscando preços em Pacheco, Pague Menos e Venancio...</span>
          </div>
        )}
        {results && (
          <>
            <FilterBar filtro={filtro} onChange={setFiltro} contagens={contagens} />
            <PriceTable results={resultadosFiltrados} query={searched} />
          </>
        )}
      </main>
      <footer className="app-footer">
        <p>Preços podem variar. Consulte sempre a farmácia antes de comprar.</p>
      </footer>
    </div>
  )
}

export default App
