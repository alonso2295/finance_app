import { useEffect, useState } from 'react'
import { Button } from '../components/Button'
import { EmptyState } from '../components/EmptyState'
import { PageLoader } from '../components/PageLoader'
import { CategoryFormModal } from '../components/CategoryFormModal'
import { ConfirmModal } from '../components/ConfirmModal'
import { useToast } from '../context/ToastContext'
import { categoriesApi } from '../api/categories'
import { ApiError } from '../api/client'
import type { Category, CategoryInput } from '../types/category'

const TYPE_LABEL: Record<Category['type'], string> = {
  INCOME: 'Ingreso',
  EXPENSE: 'Gasto',
}

export function CategoriesPage() {
  const { showToast } = useToast()
  const [categories, setCategories] = useState<Category[]>([])
  const [isLoading, setIsLoading] = useState(true)
  const [loadError, setLoadError] = useState<string | null>(null)

  const [formCategory, setFormCategory] = useState<Category | null>(null)
  const [isFormOpen, setIsFormOpen] = useState(false)
  const [categoryToDelete, setCategoryToDelete] = useState<Category | null>(null)
  const [isDeleting, setIsDeleting] = useState(false)

  async function loadCategories() {
    setIsLoading(true)
    setLoadError(null)
    try {
      const data = await categoriesApi.list()
      setCategories(data)
    } catch (err) {
      setLoadError(
        err instanceof ApiError ? err.message : 'No fue posible cargar las categorías.',
      )
    } finally {
      setIsLoading(false)
    }
  }

  useEffect(() => {
    void loadCategories()
  }, [])

  function openCreateForm() {
    setFormCategory(null)
    setIsFormOpen(true)
  }

  function openEditForm(category: Category) {
    setFormCategory(category)
    setIsFormOpen(true)
  }

  async function handleFormSubmit(payload: CategoryInput) {
    try {
      if (formCategory) {
        await categoriesApi.update(formCategory.id, {
          name: payload.name,
          color: payload.color,
          icon: payload.icon,
        })
        showToast('Categoría actualizada correctamente.')
      } else {
        await categoriesApi.create(payload)
        showToast('Categoría creada correctamente.')
      }
      setIsFormOpen(false)
      await loadCategories()
    } catch (err) {
      throw new Error(err instanceof ApiError ? err.message : 'No fue posible guardar la categoría.')
    }
  }

  async function handleConfirmDelete() {
    if (!categoryToDelete) return
    setIsDeleting(true)
    try {
      await categoriesApi.remove(categoryToDelete.id)
      showToast('Categoría eliminada correctamente.')
      setCategoryToDelete(null)
      await loadCategories()
    } catch (err) {
      showToast(
        err instanceof ApiError ? err.message : 'No fue posible eliminar la categoría.',
        'error',
      )
    } finally {
      setIsDeleting(false)
    }
  }

  return (
    <div className="flex flex-col gap-4">
      <div className="flex items-center justify-between">
        <h1 className="text-xl font-medium text-gray-900">Categorías</h1>
        <Button onClick={openCreateForm}>Nueva categoría</Button>
      </div>

      {isLoading && <PageLoader />}
      {loadError && <p className="text-danger">{loadError}</p>}

      {!isLoading && !loadError && categories.length === 0 && (
        <EmptyState message="No existen categorías registradas." />
      )}

      {!isLoading && categories.length > 0 && (
        <div className="overflow-x-auto rounded-xl border border-gray-200">
          <table className="w-full min-w-[480px] text-left text-sm">
            <thead className="bg-gray-50 text-secondary">
              <tr>
                <th className="px-4 py-3 font-medium">Nombre</th>
                <th className="px-4 py-3 font-medium">Tipo</th>
                <th className="px-4 py-3 font-medium">Color</th>
                <th className="px-4 py-3 font-medium">Icono</th>
                <th className="px-4 py-3 font-medium">Acciones</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-gray-100">
              {categories.map((category) => (
                <tr key={category.id}>
                  <td className="px-4 py-3 text-gray-900">{category.name}</td>
                  <td className="px-4 py-3 text-secondary">{TYPE_LABEL[category.type]}</td>
                  <td className="px-4 py-3">
                    {category.color && (
                      <span
                        className="inline-block h-4 w-4 rounded-full border border-gray-300"
                        style={{ backgroundColor: category.color }}
                      />
                    )}
                  </td>
                  <td className="px-4 py-3">{category.icon}</td>
                  <td className="px-4 py-3">
                    <div className="flex gap-3">
                      <button
                        type="button"
                        className="text-primary hover:underline"
                        onClick={() => openEditForm(category)}
                      >
                        Editar
                      </button>
                      <button
                        type="button"
                        className="text-danger hover:underline"
                        onClick={() => setCategoryToDelete(category)}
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
      )}

      <CategoryFormModal
        isOpen={isFormOpen}
        category={formCategory}
        onClose={() => setIsFormOpen(false)}
        onSubmit={handleFormSubmit}
      />

      <ConfirmModal
        isOpen={!!categoryToDelete}
        title="Eliminar categoría"
        message={`¿Seguro que deseas eliminar "${categoryToDelete?.name}"? Esta acción no se puede deshacer.`}
        isConfirming={isDeleting}
        onConfirm={handleConfirmDelete}
        onCancel={() => setCategoryToDelete(null)}
      />
    </div>
  )
}
