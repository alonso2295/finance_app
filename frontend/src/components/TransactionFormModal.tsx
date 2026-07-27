import { useEffect, useState, type FormEvent } from 'react'
import { Modal } from './Modal'
import { Button } from './Button'
import { Input } from './Input'
import { Select } from './Select'
import type { Category } from '../types/category'
import type { Transaction, TransactionInput } from '../types/transaction'

const MONTH_NAMES = [
  'Enero', 'Febrero', 'Marzo', 'Abril', 'Mayo', 'Junio',
  'Julio', 'Agosto', 'Septiembre', 'Octubre', 'Noviembre', 'Diciembre',
]

interface TransactionFormModalProps {
  isOpen: boolean
  title: string
  transaction: Transaction | null
  categories: Category[]
  onClose: () => void
  onSubmit: (payload: TransactionInput) => Promise<void>
}

function today() {
  return new Date().toISOString().slice(0, 10)
}

function emptyForm() {
  const now = new Date()
  return {
    transaction_date: today(),
    financial_month: now.getMonth() + 1,
    financial_year: now.getFullYear(),
    category_id: '',
    amount: '',
    description: '',
  }
}

export function TransactionFormModal({
  isOpen,
  title,
  transaction,
  categories,
  onClose,
  onSubmit,
}: TransactionFormModalProps) {
  const [form, setForm] = useState(emptyForm())
  const [error, setError] = useState<string | null>(null)
  const [isSubmitting, setIsSubmitting] = useState(false)

  useEffect(() => {
    if (transaction) {
      setForm({
        transaction_date: transaction.transaction_date,
        financial_month: transaction.financial_month,
        financial_year: transaction.financial_year,
        category_id: transaction.category_id,
        amount: transaction.amount,
        description: transaction.description ?? '',
      })
    } else {
      setForm(emptyForm())
    }
    setError(null)
  }, [transaction, isOpen])

  async function handleSubmit(event: FormEvent) {
    event.preventDefault()
    setError(null)

    const amountValue = Number(form.amount)
    if (!form.category_id) {
      setError('La categoría es obligatoria.')
      return
    }
    if (!form.transaction_date) {
      setError('La fecha es obligatoria.')
      return
    }
    if (!amountValue || amountValue <= 0) {
      setError('El monto debe ser mayor que cero.')
      return
    }

    setIsSubmitting(true)
    try {
      await onSubmit({
        category_id: form.category_id,
        amount: amountValue,
        description: form.description.trim() || null,
        transaction_date: form.transaction_date,
        financial_month: Number(form.financial_month),
        financial_year: Number(form.financial_year),
      })
    } catch (err) {
      setError(err instanceof Error ? err.message : 'No fue posible guardar el movimiento.')
    } finally {
      setIsSubmitting(false)
    }
  }

  return (
    <Modal title={title} isOpen={isOpen} onClose={onClose}>
      <form onSubmit={handleSubmit} className="flex flex-col gap-4" noValidate>
        <Input
          label="Fecha"
          name="transaction_date"
          type="date"
          value={form.transaction_date}
          onChange={(e) => setForm((f) => ({ ...f, transaction_date: e.target.value }))}
        />

        <div className="grid grid-cols-2 gap-3">
          <Select
            label="Mes financiero"
            name="financial_month"
            value={form.financial_month}
            onChange={(e) => setForm((f) => ({ ...f, financial_month: Number(e.target.value) }))}
          >
            {MONTH_NAMES.map((name, index) => (
              <option key={name} value={index + 1}>
                {name}
              </option>
            ))}
          </Select>

          <Input
            label="Año financiero"
            name="financial_year"
            type="number"
            value={form.financial_year}
            onChange={(e) => setForm((f) => ({ ...f, financial_year: Number(e.target.value) }))}
          />
        </div>

        <Select
          label="Categoría"
          name="category_id"
          value={form.category_id}
          onChange={(e) => setForm((f) => ({ ...f, category_id: e.target.value }))}
        >
          <option value="">Selecciona una categoría</option>
          {categories.map((category) => (
            <option key={category.id} value={category.id}>
              {category.name}
            </option>
          ))}
        </Select>

        <Input
          label="Monto"
          name="amount"
          type="number"
          step="0.01"
          min="0.01"
          value={form.amount}
          onChange={(e) => setForm((f) => ({ ...f, amount: e.target.value }))}
        />

        <div className="flex flex-col gap-1">
          <label htmlFor="description" className="text-sm font-medium text-gray-700">
            Descripción (opcional)
          </label>
          <textarea
            id="description"
            value={form.description}
            onChange={(e) => setForm((f) => ({ ...f, description: e.target.value }))}
            rows={2}
            className="rounded-lg border border-gray-300 px-3 py-2 text-sm focus:border-primary focus:outline-none focus:ring-1 focus:ring-primary"
          />
        </div>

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
