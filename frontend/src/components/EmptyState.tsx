export function EmptyState({ message }: { message: string }) {
  return (
    <div className="flex flex-col items-center justify-center gap-2 rounded-xl border border-dashed border-gray-300 py-12 text-center text-secondary">
      <p>{message}</p>
    </div>
  )
}
