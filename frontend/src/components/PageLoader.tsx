import { Spinner } from './Spinner'

export function PageLoader({ label = 'Cargando...' }: { label?: string }) {
  return (
    <div className="flex items-center gap-2 py-4 text-secondary">
      <Spinner />
      <span>{label}</span>
    </div>
  )
}
