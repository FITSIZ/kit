const R = typeof React !== 'undefined' ? React : require('react');

const CARD_VARIANT = {
  surface: { background: '#1A1A1A', color: '#FFFFFF' },
  accent:  { background: '#42BA1A', color: '#121212' },
  lime:    { background: '#C2D918', color: '#121212' },
  outline: { background: 'transparent', color: '#FFFFFF', boxShadow: 'inset 0 0 0 1px #2A2A2A' },
};

export function Card({ children, variant = 'surface', large = false, ...rest }) {
  return R.createElement('div', {
    style: {
      borderRadius: large ? 24 : 20,
      padding: large ? 32 : 24,
      ...CARD_VARIANT[variant],
    },
    ...rest,
  }, children);
}
