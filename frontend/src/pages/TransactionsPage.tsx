import { useEffect, useMemo, useState } from 'react'
import { Button } from '../components/Button'
import { Select } from '../components/Select'
import { EmptyState } from '../components/EmptyState'
import { PageLoader } from '../components/PageLoader'
import { TransactionFormModal } from '../components/TransactionFormModal'
import { ConfirmModal } from '../components/ConfirmModal'
import { useToast } from '../context/ToastContext'
import { categoriesApi } from '../api/categories'
import { createTransactionsApi, type TransactionResource } from '../api/transactions'
import { ApiError } from '../api/client'
import type { Category, CategoryType } from '../types/category'
import type { Transaction, TransactionFilters, TransactionInput } from '../types/transaction'

const MONTH_NAMES = [
  'Enero', 'Febrero', 'Marzo', 'Abril', 'Mayo', 'Junio',
  'Julio', 'Agosto', 'Septiembre', 'Octubre', 'Noviembre', 'Diciembre',
]

const PAGE_SIZE = 20

interface TransactionsPageProps {
  resource: TransactionResource
  categoryType: CategoryType
  title: string
}

export function TransactionsPage({ resource, categoryType, title }: TransactionsPageProps) {
  const { showToast } = useToast()
  const api = useMemo(() => createTransactionsApi(resource), [resource])

  const [categories, setCategories] = useState<Category[]>([])
  const [items, setItems] = useState<Transaction[]>([])
  const [total, setTotal] = useState(0);
  const [page, setPage] = useState(1)
  const [isLoading, setIsLoading] = useState(true)
  const [loadError, setLoadError] = useState<string | null>(null)

  const now = new Date()
  const [filters, setFilters] = useState<TransactionFilters>({
    financial_month: now.getMonth() + 1,
    financial_year: now.getFullYear(),
    category_id: undefined,
  })

  const [formItem, setFormItem] = useState<Transaction | null>(null)
  const [isFormOpen, setIsFormOpen] = useState(false)
  const [itemToDelete, setItemToDelete] = useState<Transaction | null>(null)
  const [isDeleting, setIsDeleting] = useState(false)

  const relevantCategories = categories.filter((c) => c.type === categoryType)
  const categoryById = new Map(categories.map((c) => [c.id, c]))

  async function loadCategories() {
    try {
      const data = await categoriesApi.list()
      setCategories(data)
    } catch {
      // handled by the categories page; here we degrade gracefully
    }
  }

  async function loadItems() {
    setIsLoading(true)
    setLoadError(null)
    try {
      const data = await api.list(filters, page, PAGE_SIZE)
      setItems(data.items)
      setTotal(data.total)
    } catch (err) {
      setLoadError(err instanceof ApiError ? err.message : 'No fue posible cargar los movimientos.')
    } finally {
      setIsLoading(false)
    }
  }

  useEffect(() => {
    void loadCategories()
  }, [])

  useEffect(() => {
    void loadItems()
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [resource, filters, page])

  function openCreateForm() {
    setFormItem(null)
    setIsFormOpen(true)
  }

  function openEditForm(item: Transaction) {
    setFormItem(item)
    setIsFormOpen(true)
  }

  async function handleFormSubmit(payload: TransactionInput) {
    try {
      if (formItem) {
        await api.update(formItem.id, payload)
        showToast('Movimiento actualizado correctamente.')
      } else {
        await api.create(payload)
        showToast('Movimiento registrado correctamente.')
      }
      setIsFormOpen(false)
      await loadItems()
    } catch (err) {
      throw new Error(
        err instanceof ApiError ? err.message : 'No fue posible guardar el movimiento.',
      )
    }
  }

  async function handleConfirmDelete() {
    if (!itemToDelete) return
    setIsDeleting(true)
    try {
      await api.remove(itemToDelete.id)
      showToast('Movimiento eliminado correctamente.')
      setItemToDelete(null)
      await loadItems()
    } catch (err) {
      showToast(
        err instanceof ApiError ? err.message : 'No fue posible eliminar el movimiento.',
        'error',
      )
    } finally {
      setIsDeleting(false)
    }
  }

  const totalPages = Math.max(1, Math.ceil(total / PAGE_SIZE))
  const currencyFormatter = new Intl.NumberFormat('es-PE', { style: 'currency', currency: 'PEN' })

  return (
    <div className="flex flex-col gap-4">
      <div className="flex items-center justify-between">
        <h1 className="text-xl font-medium text-gray-900">{title}</h1>
        <Button onClick={openCreateForm}>Nuevo {title === 'Gastos' ? 'gasto' : 'ingreso'}</Button>
      </div>

      <div className="grid grid-cols-2 gap-3 sm:grid-cols-3 md:max-w-xl">
        <Select
          label="Mes"
          name="filter_month"
          value={filters.financial_month ?? ''}
          onChange={(e) => {
            setPage(1)
            setFilters((f) => ({
              ...f,
              financial_month: e.target.value ? Number(e.target.value) : undefined,
            }))
          }}
        >
          <option value="">Todos</option>
          {MONTH_NAMES.map((name, index) => (
            <option key={name} value={index + 1}>
              {name}
            </option>
          ))}
        </Select>

        <Select
          label="Año"
          name="filter_year"
          value={filters.financial_year ?? ''}
          onChange={(e) => {
            setPage(1)
            setFilters((f) => ({
              ...f,
              financial_year: e.target.value ? Number(e.target.value) : undefined,
            }))
          }}
        >
          <option value="">Todos</option>
          {Array.from({ length: 6 }, (_, i) => now.getFullYear() - 3 + i).map((year) => (
            <option key={year} value={year}>
              {year}
            </option>
          ))}
        </Select>

        <Select
          label="Categoría"
          name="filter_category"
          value={filters.category_id ?? ''}
          onChange={(e) => {
            setPage(1)
            setFilters((f) => ({ ...f, category_id: e.target.value || undefined }))
          }}
        >
          <option value="">Todas</option>
          {relevantCategories.map((category) => (
            <option key={category.id} value={category.id}>
              {category.name}
            </option>
          ))}
        </Select>
      </div>

      {isLoading && <PageLoader />}
      {loadError && <p className="text-danger">{loadError}</p>}

      {!isLoading && !loadError && items.length === 0 && (
        <EmptyState message={`No existen ${title.toLowerCase()} registrados para este período.`} />
      )}

      {!isLoading && items.length > 0 && (
        <>
          <div className="overflow-x-auto rounded-xl border border-gray-200">
            <table className="w-full min-w-[560px] text-left text-sm">
              <thead className="bg-gray-50 text-secondary">
                <tr>
                  <th className="px-4 py-3 font-medium">Fecha</th>
                  <th className="px-4 py-3 font-medium">Categoría</th>
                  <th className="px-4 py-3 font-medium">Descripción</th>
                  <th className="px-4 py-3 font-medium">Monto</th>
                  <th className="px-4 py-3 font-medium">Acciones</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-gray-100">
                {items.map((item) => (
                  <tr key={item.id}>
                    <td className="px-4 py-3 text-gray-900">{item.transaction_date}</td>
                    <td className="px-4 py-3 text-secondary">
                      {categoryById.get(item.category_id)?.name ?? '—'}
                    </td>
                    <td className="px-4 py-3 text-secondary">{item.description ?? '—'}</td>
                    <td className="px-4 py-3 text-gray-900">
                      {currencyFormatter.format(Number(item.amount))}
                    </td>
                    <td className="px-4 py-3">
                      <div className="flex gap-3">
                        <button
                          type="button"
                          className="text-primary hover:underline"
                          onClick={() => openEditForm(item)}
                        >
                          Editar
                        </button>
                        <button
                          type="button"
                          className="text-danger hover:underline"
                          onClick={() => setItemToDelete(item)}
                        >
                          Eliminar
                        </button>
                      </div>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>

          {totalPages > 1 && (
            <div className="flex items-center justify-between text-sm text-secondary">
              <Button
                variant="secondary"
                disabled={page <= 1}
                onClick={() => setPage((p) => Math.max(1, p - 1))}
              >
                Anterior
              </Button>
              <span>
                Página {page} de {totalPages}
              </span>
              <Button
                variant="secondary"
                disabled={page >= totalPages}
                onClick={() => setPage((p) => Math.min(totalPages, p + 1))}
              >
                Siguiente
              </Button>
            </div>
          )}
        </>
      )}

      <TransactionFormModal
        isOpen={isFormOpen}
        title={formItem ? `Editar ${title === 'Gastos' ? 'gasto' : 'ingreso'}` : `Nuevo ${title === 'Gastos' ? 'gasto' : 'ingreso'}`}
        transaction={formItem}
        categories={relevantCategories}
        onClose={() => setIsFormOpen(false)}
        onSubmit={handleFormSubmit}
      />

      <ConfirmModal
        isOpen={!!itemToDelete}
        title={`Eliminar ${title === 'Gastos' ? 'gasto' : 'ingreso'}`}
        message="¿Seguro que deseas eliminar este movimiento? Esta acción no se puede deshacer."
        isConfirming={isDeleting}
        onConfirm={handleConfirmDelete}
        onCancel={() => setItemToDelete(null)}
      />
    </div>
  )
}
