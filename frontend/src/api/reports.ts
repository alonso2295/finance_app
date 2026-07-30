import { ApiError } from './client'

const API_URL = import.meta.env.VITE_API_URL as string

function extractFilename(contentDisposition: string | null): string {
  const match = contentDisposition?.match(/filename="?([^"]+)"?/)
  return match ? match[1] : 'reporte_financiero.xlsx'
}

async function downloadFinancialSummary(startDate: string, endDate: string): Promise<void> {
  let response: Response
  try {
    response = await fetch(
      `${API_URL}/reports/financial-summary?start_date=${startDate}&end_date=${endDate}`,
      {
        method: 'GET',
        credentials: 'include',
      },
    )
  } catch {
    throw new ApiError(0, 'Revise su conexión e intente nuevamente.')
  }

  if (!response.ok) {
    throw new ApiError(response.status, 'No fue posible generar el reporte.')
  }

  const blob = await response.blob()
  const filename = extractFilename(response.headers.get('Content-Disposition'))

  const url = URL.createObjectURL(blob)
  const link = document.createElement('a')
  link.href = url
  link.download = filename
  document.body.appendChild(link)
  link.click()
  link.remove()
  URL.revokeObjectURL(url)
}

export const reportsApi = {
  downloadFinancialSummary,
}
