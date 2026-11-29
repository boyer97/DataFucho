import { useEffect, useState } from 'react'
import { getHealth } from './lib/api'

function App() {
  const [status, setStatus] = useState('Checking...')
  const [error, setError] = useState<string | null>(null)
  
  useEffect(() => {
	  getHealth()
	  .then((data) => setStatus(data.status))
	  .catch((err: Error) => setError(err.message))
	  }, [])

  return (
	<main>
		<h1>DataFucho</h1>
		<h2>Plataforma de Análisis de Datos de Fútbol</h2>
	
		{error ? (
			<p>API unavailable: {error}</p>
			) : (
			<p>Backend status: {status}</p>	
			)}
	</main>
  )
}

export default App
