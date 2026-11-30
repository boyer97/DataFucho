export type HealthResponse = {
	status: string
	}

export async function getHealth(): Promise<HealthResponse> {
	const response = await fetch('/api/health')
	
	if (!response.ok) {
		throw new Error('API error: ${response.status}')
		}
		
	return response.json() as Promise<HealthResponse>
}
