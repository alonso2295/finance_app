// Categorical palette — fixed order, validated for CVD-safety.
// See dataviz skill reference/palette.md. Never cycle or reassign by rank.
export const CATEGORICAL_PALETTE = [
  '#2a78d6', // 1 blue
  '#eb6834', // 2 orange
  '#1baf7a', // 3 aqua
  '#eda100', // 4 yellow
  '#e87ba4', // 5 magenta
  '#008300', // 6 green
  '#4a3aa7', // 7 violet
  '#e34948', // 8 red
]

export const INCOME_COLOR = CATEGORICAL_PALETTE[0]
export const EXPENSE_COLOR = CATEGORICAL_PALETTE[1]

export const CHART_INK = {
  primary: '#0b0b0b',
  secondary: '#52514e',
  muted: '#898781',
  grid: '#e1e0d9',
  baseline: '#c3c2b7',
}
