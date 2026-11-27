// FITSIZ Design System 2.0.0-draft.1 — черновик, на согласовании.
// Сгенерировано tools/build_tokens.py из tokens.json. Вручную не править.
// Размеры — числа в px (dp). Тени — строки CSS box-shadow: в React Native
// они работают через стиль boxShadow (React Native 0.76+, новая архитектура).
// Градиент кнопки — строка CSS; в RN используйте LinearGradient с теми же стопами.
export const tokens = {
  "meta": {
    "version": "2.0.0-draft.1",
    "status": "на согласовании",
    "date": "2026-11-27"
  },
  "color": {
    "brand": {
      "black": "#121212",
      "white": "#FFFFFF",
      "green": "#42BA1A",
      "lime": "#C2D918"
    },
    "green": {
      "50": "#EEFAEB",
      "100": "#DEF5D6",
      "200": "#C0ECB1",
      "300": "#8FEB70",
      "400": "#64E33A",
      "500": "#42BA1A",
      "600": "#369815",
      "700": "#2B7911",
      "800": "#215E0D",
      "900": "#184309",
      "950": "#0E2806"
    },
    "chart": {
      "1": "#42BA1A",
      "2": "#22B8CF",
      "3": "#C2D918",
      "4": "#F5A524",
      "5": "#8B7CF6",
      "6": "#8A8F89"
    }
  },
  "theme": {
    "dark": {
      "bg": "#121212",
      "bg-2": "#0D0E0D",
      "surface-1": "#181A18",
      "surface-2": "#1F221F",
      "surface-3": "#282C28",
      "surface-4": "#323631",
      "line": "rgba(255,255,255,0.08)",
      "fg": "#FFFFFF",
      "fg-2": "#A3A9A2",
      "fg-3": "#6C726B",
      "accent-text": "#64E33A",
      "accent-fill": "#42BA1A",
      "on-accent": "#121212",
      "success": "#42BA1A",
      "info": "#22B8CF",
      "warning": "#F5A524",
      "error": "#F04438",
      "new": "#C2D918",
      "focus-ring": "#C2D918",
      "glass": "rgba(34,37,34,0.58)",
      "glass-edge": "inset 0px 0px 0px 1px rgba(255,255,255,0.13)",
      "elevation": {
        "e0": "none",
        "e1": "0px 1px 2px 0px rgba(0,0,0,0.45)",
        "e2": "0px 6px 16px -4px rgba(0,0,0,0.5), 0px 1px 2px 0px rgba(0,0,0,0.35)",
        "e3": "0px 16px 36px -10px rgba(0,0,0,0.6), 0px 3px 8px 0px rgba(0,0,0,0.35)",
        "e4": "0px 30px 70px -16px rgba(0,0,0,0.7), 0px 6px 14px 0px rgba(0,0,0,0.35)",
        "highlight": "inset 0px 1px 0px 0px rgba(255,255,255,0.06)"
      }
    },
    "light": {
      "bg": "#F3F5F2",
      "bg-2": "#E9ECE7",
      "surface-1": "#FFFFFF",
      "surface-2": "#F6F8F5",
      "surface-3": "#ECEFEA",
      "surface-4": "#E1E5DF",
      "line": "rgba(18,18,18,0.09)",
      "fg": "#121212",
      "fg-2": "#5E635D",
      "fg-3": "#8A8F89",
      "accent-text": "#2B7911",
      "accent-fill": "#42BA1A",
      "on-accent": "#121212",
      "success": "#42BA1A",
      "info": "#0E7490",
      "warning": "#B54708",
      "error": "#B42318",
      "new": "#C2D918",
      "focus-ring": "#C2D918",
      "glass": "rgba(255,255,255,0.62)",
      "glass-edge": "inset 0px 0px 0px 1px rgba(255,255,255,0.85)",
      "elevation": {
        "e0": "none",
        "e1": "0px 1px 2px 0px rgba(20,32,18,0.08)",
        "e2": "0px 6px 16px -4px rgba(20,32,18,0.12), 0px 1px 2px 0px rgba(20,32,18,0.08)",
        "e3": "0px 16px 36px -10px rgba(20,32,18,0.18), 0px 3px 8px 0px rgba(20,32,18,0.08)",
        "e4": "0px 30px 70px -16px rgba(20,32,18,0.25), 0px 6px 14px 0px rgba(20,32,18,0.08)",
        "highlight": "inset 0px 0px 0px 0px rgba(0,0,0,0)"
      }
    }
  },
  "radius": {
    "xs": 6,
    "sm": 10,
    "md": 14,
    "lg": 20,
    "xl": 28,
    "full": 9999
  },
  "space": {
    "1": 4,
    "2": 8,
    "3": 12,
    "4": 16,
    "5": 20,
    "6": 24,
    "7": 32,
    "8": 40,
    "9": 56,
    "10": 80,
    "11": 120
  },
  "glass": {
    "blur": 22,
    "saturate": 1.7
  },
  "button": {
    "primary": {
      "fill": "linear-gradient(180deg, #55CF2B 0%, #42BA1A 52%, #3AA817 100%)",
      "highlight": "inset 0px 1px 0px 0px rgba(255,255,255,0.4), inset 0px -2px 0px 0px rgba(0,0,0,0.16)",
      "glow": "0px 8px 22px -8px rgba(66,186,26,0.65)",
      "text": "#121212"
    },
    "height": {
      "md": 48,
      "sm": 36
    }
  },
  "motion": {
    "duration": {
      "fast": 120,
      "base": 160,
      "slow": 200
    },
    "easing": {
      "standard": "cubic-bezier(0.25, 0.1, 0.25, 1)"
    }
  },
  "font": {
    "family": {
      "heading": "Russo One",
      "body": "Inter",
      "mono": "JetBrains Mono"
    },
    "weight": {
      "regular": 400,
      "medium": 500,
      "semibold": 600,
      "bold": 700
    },
    "familyNative": {
      "heading": {
        "400": "RussoOne-Regular"
      },
      "body": {
        "400": "Inter-Regular",
        "500": "Inter-Medium",
        "600": "Inter-SemiBold",
        "700": "Inter-Bold"
      },
      "mono": {
        "400": "JetBrainsMono-Regular",
        "500": "JetBrainsMono-Medium"
      }
    }
  }
} as const;

export type ThemeName = keyof typeof tokens.theme;
export const theme = (name: ThemeName) => tokens.theme[name];
