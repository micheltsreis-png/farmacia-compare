const LOGOS = {
  Pacheco: '🟢',
  'Pague Menos': '🔵',
  Venancio: '🟣',
}

const TIPO_BADGE = {
  generico:   { label: 'Genérico',    cls: 'badge-generico' },
  referencia: { label: 'Referência',  cls: 'badge-referencia' },
  similar:    { label: 'Similar',     cls: 'badge-similar' },
}

export default function PriceTable({ results, query }) {
  if (!results || results.length === 0) {
    return (
      <div className="alert error" style={{ marginTop: 16 }}>
        Nenhum resultado nesta categoria para "{query}".
      </div>
    )
  }

  const disponiveis = results.filter((r) => r.preco !== null)
  const menorPreco = disponiveis.length > 0
    ? Math.min(...disponiveis.map((r) => r.preco))
    : null

  return (
    <div className="price-table-wrapper">
      <table className="price-table">
        <thead>
          <tr>
            <th>Farmácia</th>
            <th>Produto</th>
            <th>Marca</th>
            <th>Tipo</th>
            <th>Preço</th>
            <th>Link</th>
          </tr>
        </thead>
        <tbody>
          {results.map((item, i) => {
            const isBest = item.preco !== null && item.preco === menorPreco
            const badge = item.tipo ? TIPO_BADGE[item.tipo] : null
            return (
              <tr key={i} className={isBest ? 'melhor-preco' : ''}>
                <td>{LOGOS[item.farmacia] || '🏪'} {item.farmacia}</td>
                <td>{item.produto || '—'}</td>
                <td className="col-brand">{item.brand || '—'}</td>
                <td>
                  {badge
                    ? <span className={`tipo-badge ${badge.cls}`}>{badge.label}</span>
                    : '—'}
                </td>
                <td>
                  {item.preco !== null ? (
                    <>
                      <span className="price-tag">
                        R$ {item.preco.toFixed(2).replace('.', ',')}
                      </span>
                      {isBest && <span className="badge-melhor">Melhor preço</span>}
                    </>
                  ) : (
                    <span className="indisponivel">Indisponível</span>
                  )}
                </td>
                <td>
                  {item.link ? (
                    <a className="link-farmacia" href={item.link} target="_blank" rel="noreferrer">
                      Ver →
                    </a>
                  ) : '—'}
                </td>
              </tr>
            )
          })}
        </tbody>
      </table>
    </div>
  )
}
