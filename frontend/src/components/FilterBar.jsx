const FILTROS = [
  { value: 'todos',      label: 'Todos' },
  { value: 'generico',   label: '💊 Genérico' },
  { value: 'referencia', label: '® Referência' },
  { value: 'similar',    label: '⚪ Similar' },
]

export default function FilterBar({ filtro, onChange, contagens }) {
  return (
    <div className="filter-bar">
      {FILTROS.map((f) => (
        <button
          key={f.value}
          className={`filter-btn ${filtro === f.value ? 'active' : ''}`}
          onClick={() => onChange(f.value)}
        >
          {f.label}
          {contagens[f.value] !== undefined && (
            <span className="filter-count">{contagens[f.value]}</span>
          )}
        </button>
      ))}
    </div>
  )
}
