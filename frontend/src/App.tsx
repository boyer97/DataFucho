import { useEffect, useState } from 'react'
import { getHealth } from './lib/api'
import type { HealthResponse } from './lib/api'

function App() {
  const [health, setHealth] = useState<HealthResponse | null>(null)
  const [error, setError] = useState<string | null>(null)
  
  useEffect(() => {
	  getHealth()
	  .then((data: HealthResponse) => {
		  setHealth(data)
		  })
	  .catch((err: Error) => {
		  setError(err.message)
		  })
	  }, [])

  return (
	<main>
		<h1>DataFucho</h1>
		<h2>Plataforma de Análisis de Datos de Fútbol</h2>
		
		{error && <p>Backend error: {error}</p>}
		{health && <p>Backend status: {health.status}</p>}
		{!health && !error && <p>Connecting to backend...</p>}
	</main>
  )
}

export default App
