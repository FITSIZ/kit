const R = typeof React !== 'undefined' ? React : require('react');

const BADGE_BASE = {
  display: 'inline-flex', alignItems: 'center', gap: 6, padding: '6px 12px',
  fontFamily: 'Inter, system-ui, sans-serif', fontWeight: 700, fontSize: 12,
  textTransform: 'uppercase', letterSpacing: '0.06em', borderRadius: 16,
};
const BADGE_VARIANT = {
  green:   { background: '#42BA1A', color: '#121212' },
  lime:    { background: '#C2D918', color: '#121212' },
  outline: { background: 'transparent', color: '#FFFFFF', boxShadow: 'inset 0 0 0 1px #FFFFFF' },
  ghost:   { background: '#232323', color: '#FFFFFF' },
};

export function Badge({ children, variant = 'green', ...rest }) {
  return R.createElement('span', {
    style: { ...BADGE_BASE, ...BADGE_VARIANT[variant] },
    ...rest,
  }, children);
}
