// FITSIZ Design System 2027 · 2027.1.0 · 2026-11-27
// Сгенерировано tools/build_tokens.py из tokens.json. Вручную не править.
// React Native / Expo: размеры — числа (dp), длительности — мс.
// Тени — строки CSS box-shadow: стиль boxShadow в React Native 0.76+ (новая архитектура).
// Градиенты — { css, stops }: stops передайте в LinearGradient (expo-linear-gradient).
// Стекло — BlurView (expo-blur) с intensity по glass.blur и цветом заливки theme.*.glass*.
export const tokens = {
  "meta": {
    "name": "FITSIZ Design System 2027",
    "version": "2027.1.0",
    "date": "2026-11-27",
    "status": "принята"
  },
  "color": {
    "brand": {
      "black": "#121212",
      "white": "#FFFFFF",
      "green": "#42BA1A",
      "lime": "#C2D918",
      "ultraviolet": "#7B5CFF"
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
    "uv": {
      "50": "#F3F0FF",
      "100": "#E6E0FF",
      "200": "#CEC2FF",
      "300": "#B3A1FF",
      "400": "#9A82FF",
      "500": "#7B5CFF",
      "600": "#6A4AF5",
      "700": "#5236C2",
      "800": "#3F2A96",
      "900": "#2C1F69",
      "950": "#1A1530"
    },
    "status": {
      "info": "#22B8CF",
      "warn": "#F5A524",
      "danger": "#F04438"
    },
    "chart": {
      "1": "#42BA1A",
      "2": "#7B5CFF",
      "3": "#22B8CF",
      "4": "#F5A524",
      "5": "#C2D918",
      "6": "#8A8F89"
    }
  },
  "gradient": {
    "aurora-dark": "radial-gradient(45% 55% at 15% 20%, rgba(66,186,26,.55), transparent 70%), radial-gradient(50% 60% at 85% 15%, rgba(123,92,255,.70), transparent 70%), radial-gradient(45% 50% at 60% 95%, rgba(34,184,207,.30), transparent 70%), #0B0B12",
    "aurora-light": "radial-gradient(45% 55% at 15% 20%, rgba(143,235,112,.70), transparent 70%), radial-gradient(50% 60% at 85% 15%, rgba(179,161,255,.85), transparent 70%), radial-gradient(45% 50% at 60% 95%, rgba(34,184,207,.30), transparent 70%), #F3F5F2",
    "protect": "linear-gradient(120deg, #42BA1A, #7B5CFF)",
    "uv": "linear-gradient(135deg, #9A82FF 0%, #7B5CFF 45%, #5236C2 100%)",
    "weld": "linear-gradient(135deg, #8FEB70 0%, #42BA1A 55%, #2B7911 100%)",
    "spectrum": "linear-gradient(90deg, #42BA1A, #C2D918 30%, #7B5CFF 70%, #22B8CF)"
  },
  "theme": {
    "dark": {
      "bg": "#0C0D0C",
      "bg-2": "#121212",
      "s1": "#161816",
      "s2": "#1D201D",
      "s3": "#262A26",
      "s4": "#313531",
      "line": "rgba(255,255,255,.09)",
      "line-2": "rgba(255,255,255,.16)",
      "fg": "#FFFFFF",
      "fg-2": "#A3A9A2",
      "fg-3": "#6C726B",
      "green-text": "#64E33A",
      "uv-text": "#B3A1FF",
      "info-text": "#4FD0E2",
      "warn-text": "#F5A524",
      "danger-text": "#FF6B61",
      "green-soft": "rgba(66,186,26,.14)",
      "uv-soft": "rgba(123,92,255,.18)",
      "info-soft": "rgba(34,184,207,.14)",
      "warn-soft": "rgba(245,165,36,.14)",
      "danger-soft": "rgba(240,68,56,.14)",
      "aurora": "radial-gradient(45% 55% at 15% 20%, rgba(66,186,26,.55), transparent 70%), radial-gradient(50% 60% at 85% 15%, rgba(123,92,255,.70), transparent 70%), radial-gradient(45% 50% at 60% 95%, rgba(34,184,207,.30), transparent 70%), #0B0B12",
      "glass-thin": "rgba(30,32,40,.30)",
      "glass": "rgba(26,28,34,.48)",
      "glass-thick": "rgba(22,23,28,.70)",
      "glass-edge-a": "rgba(255,255,255,.34)",
      "glass-edge-b": "rgba(255,255,255,.05)",
      "glass-spec": "rgba(255,255,255,.16)",
      "shadow-1": "0 1px 2px rgba(0,0,0,.4)",
      "shadow-2": "0 10px 30px -12px rgba(0,0,0,.6)",
      "shadow-3": "0 30px 70px -20px rgba(0,0,0,.75)"
    },
    "light": {
      "bg": "#F3F5F2",
      "bg-2": "#E9ECE7",
      "s1": "#FFFFFF",
      "s2": "#F6F8F5",
      "s3": "#ECEFEA",
      "s4": "#E1E5DF",
      "line": "rgba(18,18,18,.09)",
      "line-2": "rgba(18,18,18,.16)",
      "fg": "#121212",
      "fg-2": "#5E635D",
      "fg-3": "#8A8F89",
      "green-text": "#2B7911",
      "uv-text": "#6646E6",
      "info-text": "#0E7490",
      "warn-text": "#B54708",
      "danger-text": "#B42318",
      "green-soft": "rgba(66,186,26,.13)",
      "uv-soft": "rgba(123,92,255,.12)",
      "info-soft": "rgba(14,116,144,.10)",
      "warn-soft": "rgba(245,165,36,.16)",
      "danger-soft": "rgba(240,68,56,.10)",
      "aurora": "radial-gradient(45% 55% at 15% 20%, rgba(143,235,112,.70), transparent 70%), radial-gradient(50% 60% at 85% 15%, rgba(179,161,255,.85), transparent 70%), radial-gradient(45% 50% at 60% 95%, rgba(34,184,207,.30), transparent 70%), #F3F5F2",
      "glass-thin": "rgba(255,255,255,.35)",
      "glass": "rgba(255,255,255,.55)",
      "glass-thick": "rgba(255,255,255,.78)",
      "glass-edge-a": "rgba(255,255,255,.95)",
      "glass-edge-b": "rgba(255,255,255,.35)",
      "glass-spec": "rgba(255,255,255,.7)",
      "shadow-1": "0 1px 2px rgba(20,24,40,.06)",
      "shadow-2": "0 10px 30px -12px rgba(20,24,40,.16)",
      "shadow-3": "0 30px 70px -20px rgba(20,24,40,.28)"
    }
  },
  "radius": {
    "xs": 6,
    "sm": 12,
    "md": 16,
    "lg": 24,
    "xl": 32,
    "2xl": 44,
    "full": 999
  },
  "glass": {
    "blur": {
      "thin": 12,
      "regular": 24,
      "thick": 40
    },
    "saturate": {
      "thin": 1.7,
      "regular": 1.8,
      "thick": 1.9
    },
    "edge": "linear-gradient(150deg, var(--fz-glass-edge-a), var(--fz-glass-edge-b) 40%, var(--fz-glass-edge-b) 60%, var(--fz-glass-edge-a))",
    "highlight": "radial-gradient(120% 60% at 20% 0%, rgba(255,255,255,.14), transparent 50%)"
  },
  "motion": {
    "ease": "cubic-bezier(.2,.7,.2,1)",
    "duration": {
      "fast": 140,
      "base": 220,
      "slow": 600
    },
    "ambient": {
      "shimmer": 3600,
      "ring": 8000,
      "flow": 8000,
      "aurora": 24000,
      "skeleton": 1600
    }
  },
  "font": {
    "family": {
      "display": "Russo One",
      "ui": "Inter",
      "mono": "JetBrains Mono"
    },
    "weight": {
      "light": 300,
      "regular": 400,
      "medium": 500,
      "semibold": 600
    },
    "familyNative": {
      "display": {
        "400": "RussoOne-Regular"
      },
      "ui": {
        "300": "Inter-Light",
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
  },
  "typography": {
    "display": {
      "fontFamily": "Inter",
      "fontWeight": 300,
      "fontSize": 96,
      "lineHeight": 1,
      "letterSpacing": -0.05
    },
    "h1": {
      "fontFamily": "Inter",
      "fontWeight": 400,
      "fontSize": 56,
      "lineHeight": 1.02,
      "letterSpacing": -0.03
    },
    "h2": {
      "fontFamily": "Inter",
      "fontWeight": 400,
      "fontSize": 36,
      "lineHeight": 1.1,
      "letterSpacing": -0.02
    },
    "h3": {
      "fontFamily": "Inter",
      "fontWeight": 600,
      "fontSize": 18,
      "lineHeight": 1.3,
      "letterSpacing": 0
    },
    "body": {
      "fontFamily": "Inter",
      "fontWeight": 400,
      "fontSize": 16,
      "lineHeight": 1.5,
      "letterSpacing": 0
    },
    "caption": {
      "fontFamily": "Inter",
      "fontWeight": 400,
      "fontSize": 13,
      "lineHeight": 1.4,
      "letterSpacing": 0
    },
    "mono": {
      "fontFamily": "JetBrains Mono",
      "fontWeight": 400,
      "fontSize": 13,
      "lineHeight": 1.4,
      "letterSpacing": 0
    }
  },
  "size": {
    "control": {
      "sm": 36,
      "md": 48,
      "lg": 56
    },
    "icon": 20
  },
  "component": {
    "button": {
      "uv-fill": "linear-gradient(180deg, #7B5CFF, #6A4AF5)",
      "green-hover": "#4CC924"
    }
  }
} as const;

export type ThemeName = keyof typeof tokens.theme;
export const theme = (name: ThemeName) => tokens.theme[name];
