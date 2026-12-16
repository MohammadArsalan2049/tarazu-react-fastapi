import { useEffect, useState } from 'react'

export default function App() {
  const [products, setProducts] = useState([])
  const [result, setResult] = useState(null)
  const [error, setError] = useState('')

  useEffect(() => {
    fetch('/api/products').then(r => r.json()).then(setProducts)
      .catch(() => setError('Backend not running — start FastAPI on port 8000'))
  }, [])

  async function check(id) {
    const r = await fetch('/api/check', {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ product_id: id })
    })
    setResult(await r.json())
  }

  return (
    <main style={{ fontFamily: 'system-ui', maxWidth: 760, margin: '2rem auto', padding: 16 }}>
      <h1>Tarazu AI</h1>
      <p>Packaged-goods compliance check — Legal Metrology Rule 6/7 + FSSAI (demo, seeded data, simulated scan).</p>
      {error && <p style={{ color: 'crimson' }}>{error}</p>}
      <ul>
        {products.map(p => (
          <li key={p.id} style={{ margin: '8px 0' }}>
            <b>{p.name}</b> — MRP ₹{p.mrp}, {p.net_quantity_g}g{' '}
            <button onClick={() => check(p.id)}>Check compliance</button>
          </li>
        ))}
      </ul>
      {result && (
        <section style={{ border: '1px solid #ccc', padding: 16, borderRadius: 8 }}>
          <h2>{result.product.name}: {result.verdict}</h2>
          {result.compliant ? <p>No issues found.</p> : (
            <ul>{[...result.rule6_issues, ...result.rule7_issues].map((i, k) => <li key={k}>{i}</li>)}</ul>
          )}
        </section>
      )}
    </main>
  )
}
