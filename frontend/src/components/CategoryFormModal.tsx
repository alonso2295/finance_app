import { useEffect, useState, type FormEvent } from 'react'
import { Modal } from './Modal'
import { Button } from './Button'
import { Input } from './Input'
import type { Category, CategoryInput, CategoryType } from '../types/category'

interface CategoryFormModalProps {
  isOpen: boolean
  category: Category | null
  onClose: () => void
  onSubmit: (payload: CategoryInput) => Promise<void>
}

const EMPTY_FORM = { name: '', type: 'EXPENSE' as CategoryType, color: '#2563eb', icon: '' }

export function CategoryFormModal({ isOpen, category, onClose, onSubmit }: CategoryFormModalProps) {
  const [form, setForm] = useState(EMPTY_FORM)
  const [error, setError] = useState<string | null>(null)
  const [isSubmitting, setIsSubmitting] = useState(false)

  useEffect(() => {
    if (category) {
      setForm({
        name: category.name,
        type: category.type,
        color: category.color ?? '#2563eb',
        icon: category.icon ?? '',
      })
    } else {
      setForm(EMPTY_FORM)
    }
    setError(null)
  }, [category, isOpen])

  async function handleSubmit(event: FormEvent) {
    event.preventDefault()
    setError(null)

    if (!form.name.trim()) {
      setError('El nombre es obligatorio.')
      return
    }

    setIsSubmitting(true)
    try {
      await onSubmit({
        name: form.name.trim(),
        type: form.type,
        color: form.color,
        icon: form.icon.trim() || null,
      })
    } catch (err) {
      setError(err instanceof Error ? err.message : 'No fue posible guardar la categoría.')
    } finally {
      setIsSubmitting(false)
    }
  }

  return (
    <Modal
      title={category ? 'Editar categoría' : 'Nueva categoría'}
      isOpen={isOpen}
      onClose={onClose}
    >
      <form onSubmit={handleSubmit} className="flex flex-col gap-4" noValidate>
        <Input
          label="Nombre"
          name="name"
          value={form.name}
          onChange={(e) => setForm((f) => ({ ...f, name: e.target.value }))}
        />

        <div className="flex flex-col gap-1">
          <label htmlFor="type" className="text-sm font-medium text-gray-700">
            Tipo
          </label>
          <select
            id="type"
            value={form.type}
            disabled={!!category}
            onChange={(e) => setForm((f) => ({ ...f, type: e.target.value as CategoryType }))}
            className="rounded-lg border border-gray-300 px-3 py-2 text-sm focus:border-primary focus:outline-none focus:ring-1 focus:ring-primary disabled:bg-gray-100"
          >
            <option value="EXPENSE">Gasto</option>
            <option value="INCOME">Ingreso</option>
          </select>
        </div>

        <div className="flex flex-col gap-1">
          <label htmlFor="color" className="text-sm font-medium text-gray-700">
            Color
          </label>
          <input
            id="color"
            type="color"
            value={form.color}
            onChange={(e) => setForm((f) => ({ ...f, color: e.target.value }))}
            className="h-10 w-16 cursor-pointer rounded border border-gray-300"
          />
        </div>

        <Input
          label="Icono (opcional)"
          name="icon"
          placeholder="Ej: 🏠"
          value={form.icon}
          onChange={(e) => setForm((f) => ({ ...f, icon: e.target.value }))}
        />

        {error && <p className="text-sm text-danger">{error}</p>}

        <div className="flex justify-end gap-2">
          <Button type="button" variant="secondary" onClick={onClose}>
            Cancelar
          </Button>
          <Button type="submit" isLoading={isSubmitting}>
            {isSubmitting ? 'Guardando...' : 'Guardar'}
          </Button>
        </div>
      </form>
    </Modal>
  )
}
