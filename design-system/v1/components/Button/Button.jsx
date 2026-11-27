const R = typeof React !== 'undefined' ? React : require('react');

const BTN_BASE = {
  display: 'inline-flex', alignItems: 'center', justifyContent: 'center', gap: 10,
  fontFamily: 'Inter, system-ui, sans-serif', fontWeight: 700, lineHeight: 1,
  textTransform: 'uppercase', letterSpacing: '0.04em',
  border: 'none', borderRadius: 16, cursor: 'pointer', whiteSpace: 'nowrap',
  transition: 'background-color .12s ease, transform .08s ease, color .12s ease',
};
const BTN_VARIANT = {
  primary: { background: '#42BA1A', color: '#121212' },
  lime:    { background: '#C2D918', color: '#121212' },
  ghost:   { background: 'transparent', color: '#FFFFFF', boxShadow: 'inset 0 0 0 1.5px #FFFFFF' },
  dark:    { background: '#232323', color: '#FFFFFF' },
};
const BTN_SIZE = {
  sm: { padding: '10px 18px', fontSize: 14 },
  md: { padding: '14px 28px', fontSize: 16 },
  lg: { padding: '18px 36px', fontSize: 18 },
};

export function Button({ children, variant = 'primary', size = 'md', onClick, ...rest }) {
  return R.createElement('button', {
    onClick,
    style: { ...BTN_BASE, ...BTN_SIZE[size], ...BTN_VARIANT[variant] },
    ...rest,
  }, children);
}
