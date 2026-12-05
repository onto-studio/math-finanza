"""Genera las 40 gráficas del libro.

Uso:  python codigo/generar_figuras.py           -> todas, en libro/figuras/*.pdf
      python codigo/generar_figuras.py c05 c11   -> solo las de esos capítulos

Cada gráfica es una función autocontenida (genera sus propios datos con una
semilla fija), de modo que puede copiarse tal cual a un notebook.
"""
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

DESTINO = Path(__file__).resolve().parent.parent / "libro" / "figuras"
GUARDAR = True
REGISTRO = []


def figura(cap):
    def deco(fn):
        fn.cap = cap
        REGISTRO.append(fn)
        return fn
    return deco


def por_capitulo():
    d = {}
    for fn in REGISTRO:
        d.setdefault(fn.cap, []).append(fn)
    return d


def estilo():
    """Estilo común: tipografía sobria, rejilla tenue, paleta fija."""
    import matplotlib.pyplot as plt
    plt.rcParams.update({
        "figure.figsize": (5.6, 3.0), "figure.dpi": 110,
        "font.family": "DejaVu Sans", "font.size": 9,
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.edgecolor": "#666666", "axes.labelcolor": "#191919",
        "axes.titlesize": 9.5, "axes.titleweight": "bold", "axes.titlelocation": "left",
        "axes.grid": True, "grid.color": "#e6e6e6", "grid.linewidth": 0.6,
        "xtick.color": "#666666", "ytick.color": "#666666",
        "lines.linewidth": 1.6, "legend.frameon": False, "legend.fontsize": 8.5,
        "axes.prop_cycle": plt.cycler(color=["#257de0", "#f47230", "#00b894",
                                             "#6a4ce2", "#ec4647", "#008a17"]),
        "savefig.bbox": "tight", "savefig.pad_inches": 0.03,
    })


AZUL, NARANJA, AQUA, VIOLETA, ROJO, VERDE = "#257de0", "#f47230", "#00b894", "#6a4ce2", "#ec4647", "#008a17"
GRIS = "#9a9a9a"


def guardar(fig, nombre):
    """En el libro guarda un PDF; en un notebook simplemente muestra la gráfica."""
    if GUARDAR:
        fig.savefig(DESTINO / f"{nombre}.pdf")
        plt.close(fig)
    else:
        plt.show()


# ============================================================================
#  Las funciones de cada gráfica se añaden a continuación, por capítulos.
# ============================================================================


# ------------------------------------------------------------------ PARTE I
@figura("c02")
def fig_interes():
    T = np.linspace(0, 30, 301)
    C, r = 1000, 0.05
    fig, ax = plt.subplots()
    ax.plot(T, C * (1 + r * T), color=GRIS, label="simple: $C(1+rT)$")
    ax.plot(T, C * (1 + r) ** T, color=AZUL, label="compuesto anual: $C(1+r)^T$")
    ax.plot(T, C * np.exp(r * T), color=NARANJA, ls="--",
            label="continuo: $Ce^{rT}$")
    ax.set_xlabel("años")
    ax.set_ylabel("euros")
    ax.set_title("1000 euros al 5 % anual")
    ax.legend(loc="upper left")
    guardar(fig, "c02-interes")


@figura("c03")
def fig_bono():
    def precio(y, c=0.04, N=1000, T=10):
        t = np.arange(1, T + 1)
        pagos = np.full(T, c * N)
        pagos[-1] += N
        return np.sum(pagos / (1 + y) ** t)

    ys = np.linspace(0.0, 0.10, 201)
    P = np.array([precio(y) for y in ys])
    y0, h = 0.04, 1e-6
    P0 = precio(y0)
    pend = (precio(y0 + h) - precio(y0 - h)) / (2 * h)   # dP/dy
    fig, ax = plt.subplots()
    ax.plot(ys * 100, P, color=AZUL, label="precio exacto")
    ax.plot(ys * 100, P0 + pend * (ys - y0), color=NARANJA, ls="--",
            label="aproximación por duración")
    ax.plot([y0 * 100], [P0], "o", color="#191919", ms=5)
    ax.annotate("par: y = cupón = 4 %", (4, P0), (5.2, 1250),
                arrowprops=dict(arrowstyle="-", color=GRIS), fontsize=8.5)
    ax.set_xlabel("rendimiento al vencimiento (%)")
    ax.set_ylabel("precio (nominal 1000)")
    ax.set_title("Bono a 10 años, cupón 4 %")
    ax.legend()
    guardar(fig, "c03-bono")


@figura("c05")
def fig_logsimple():
    R = np.linspace(-0.9, 1.5, 400)
    fig, ax = plt.subplots()
    ax.plot(R * 100, R * 100, color=GRIS, ls=":", label="$r = R$")
    ax.plot(R * 100, np.log1p(R) * 100, color=AZUL,
            label="$r = \\log(1+R)$")
    ax.axhline(0, color="#666666", lw=0.8)
    ax.axvline(0, color="#666666", lw=0.8)
    ax.set_xlabel("rentabilidad simple R (%)")
    ax.set_ylabel("rentabilidad logarítmica r (%)")
    ax.set_title("Logarítmica frente a simple")
    ax.legend(loc="upper left")
    guardar(fig, "c05-logsimple")


@figura("c06")
def fig_libro():
    compras = [(49.98, 300), (49.97, 500), (49.96, 800), (49.95, 1200),
               (49.94, 1500)]
    ventas = [(50.02, 200), (50.03, 400), (50.04, 700), (50.05, 1000),
              (50.06, 1600)]
    fig, ax = plt.subplots()
    ax.bar([p for p, _ in compras], [q for _, q in compras], width=0.008,
           color=AZUL, label="órdenes de compra (bid)")
    ax.bar([p for p, _ in ventas], [q for _, q in ventas], width=0.008,
           color=NARANJA, label="órdenes de venta (ask)")
    ax.annotate("", (49.98, 1750), (50.02, 1750),
                arrowprops=dict(arrowstyle="<->", color="#191919"))
    ax.text(50.00, 1820, "horquilla", ha="center", fontsize=8.5)
    ax.set_ylim(0, 2000)
    ax.set_xlabel("precio")
    ax.set_ylabel("cantidad (acciones)")
    ax.set_title("Profundidad del libro de órdenes")
    ax.legend(loc="upper left")
    guardar(fig, "c06-libro")


@figura("c07")
def fig_impacto():
    q = np.linspace(0, 0.10, 300)         # fracción del volumen diario
    sigma = 0.02
    raiz = sigma * np.sqrt(q)
    lineal = raiz[-1] / q[-1] * q
    fig, ax = plt.subplots()
    ax.plot(q * 100, raiz * 100, color=AZUL, label="ley de la raíz cuadrada")
    ax.plot(q * 100, lineal * 100, color=GRIS, ls=":", label="ley lineal")
    ax.set_xlabel("tamaño de la orden (% del volumen diario)")
    ax.set_ylabel("impacto en el precio (%)")
    ax.set_title("Impacto de mercado")
    ax.legend(loc="upper left")
    guardar(fig, "c07-impacto")


@figura("c08")
def fig_costes():
    rot = np.logspace(0, np.log10(252), 200)
    fig, ax = plt.subplots()
    for c, col in zip([2, 5, 10, 20], [AZUL, NARANJA, AQUA, VIOLETA]):
        ax.plot(rot, (0.10 - 2 * rot * c / 1e4) * 100, color=col,
                label=f"{c} pb por operación")
    ax.axhline(0, color="#191919", lw=0.9)
    ax.set_xscale("log")
    ax.set_ylim(-30, 12)
    ax.set_xlabel("rotaciones de la cartera al año (escala log)")
    ax.set_ylabel("rentabilidad neta anual (%)")
    ax.set_title("Rentabilidad bruta del 10 % menos costes")
    ax.legend(loc="lower left")
    guardar(fig, "c08-costes")


@figura("c09")
def fig_supervivencia():
    rng = np.random.default_rng(7)
    r = rng.normal(0.05, 0.35, size=(1000, 20))
    valor = np.exp(np.cumsum(r, axis=1))
    muerta = np.maximum.accumulate(valor < 0.3, axis=1)
    valor_real = np.where(muerta, 0.0, valor)   # al desaparecer, vale 0
    sup = ~muerta[:, -1]
    anios = np.arange(0, 21)
    todas = np.r_[1, valor_real.mean(axis=0)]
    solo_sup = np.r_[1, valor[sup].mean(axis=0)]
    fig, ax = plt.subplots()
    ax.plot(anios, solo_sup, color=NARANJA, label="solo supervivientes")
    ax.plot(anios, todas, color=AZUL, label="todas las empresas")
    ax.set_xlabel("años")
    ax.set_ylabel("valor del índice (inicio = 1)")
    ax.set_title("Sesgo de supervivencia (datos simulados)")
    ax.legend(loc="upper left")
    guardar(fig, "c09-supervivencia")


@figura("c10")
def fig_forward():
    S = np.linspace(60, 140, 200)
    F = 100
    fig, ax = plt.subplots()
    ax.plot(S, S - F, color=AZUL, label="posición larga: $S_T - F$")
    ax.plot(S, F - S, color=NARANJA, label="posición corta: $F - S_T$")
    ax.axhline(0, color="#666666", lw=0.8)
    ax.axvline(F, color=GRIS, lw=0.8, ls=":")
    ax.set_xlabel("precio del subyacente al vencimiento $S_T$")
    ax.set_ylabel("resultado")
    ax.set_title("Contrato a plazo con F = 100")
    ax.legend(loc="upper center")
    guardar(fig, "c10-forward")


@figura("c11")
def fig_opciones():
    S = np.linspace(60, 140, 400)
    K, prima = 100, 8
    fig, ax = plt.subplots()
    ax.plot(S, np.maximum(S - K, 0) - prima, color=AZUL,
            label="comprar call")
    ax.plot(S, np.maximum(K - S, 0) - prima, color=NARANJA,
            label="comprar put")
    ax.axhline(0, color="#666666", lw=0.8)
    ax.axhline(-prima, color=GRIS, lw=0.8, ls=":")
    ax.text(61, -prima + 1.2, "pérdida máxima = prima", fontsize=8.5,
            color="#666666")
    ax.set_xlabel("precio del subyacente al vencimiento $S_T$")
    ax.set_ylabel("resultado neto")
    ax.set_title("Opciones compradas (K = 100, prima = 8)")
    ax.legend(loc="upper center")
    guardar(fig, "c11-opciones")


# ----------------------------------------------------------------- PARTE II
@figura("c13")
def fig_dados():
    sumas = np.arange(2, 13)
    exacta = (6 - np.abs(sumas - 7)) / 36
    rng = np.random.default_rng(3)
    s = rng.integers(1, 7, size=(10_000, 2)).sum(axis=1)
    frec = np.array([(s == k).mean() for k in sumas])
    fig, ax = plt.subplots(figsize=(5.0, 2.7))
    ax.bar(sumas, exacta, color=AZUL, width=0.7, label="probabilidad exacta")
    ax.plot(sumas, frec, "o", color=NARANJA, ms=5,
            label="frecuencia en 10 000 lanzamientos")
    ax.set_xticks(sumas)
    ax.set_xlabel("suma de dos dados")
    ax.set_ylabel("probabilidad")
    ax.set_title("Distribución de la suma de dos dados")
    ax.set_ylim(0, 0.235)
    ax.legend(loc="upper center", ncol=2)
    guardar(fig, "c13-dados")


@figura("c15")
def fig_colas():
    from scipy import stats
    x = np.linspace(-8, 8, 801)
    nu = 3
    esc = np.sqrt((nu - 2) / nu)
    fn = stats.norm.pdf(x)
    ft = stats.t.pdf(x / esc, nu) / esc
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.2, 2.7))
    for ax, log in [(a1, False), (a2, True)]:
        ax.plot(x, fn, color=AZUL, label="normal")
        ax.plot(x, ft, color=NARANJA, label="t de Student (3)")
        ax.set_xlabel("desviaciones típicas")
        if log:
            ax.set_yscale("log")
            ax.set_ylim(1e-14, 1)
            ax.set_title("Escala logarítmica")
        else:
            ax.set_xlim(-5, 5)
            ax.set_title("Escala lineal")
    a1.set_ylabel("densidad")
    a1.legend(loc="upper left", fontsize=7.5)
    fig.tight_layout()
    guardar(fig, "c15-colas")


@figura("c15")
def fig_lognormal():
    from scipy import stats
    s, m = 0.40, np.log(100)
    x = np.linspace(1, 300, 600)
    f = stats.lognorm.pdf(x, s, scale=np.exp(m))
    fig, ax = plt.subplots(figsize=(5.2, 2.8))
    ax.plot(x, f, color=AZUL)
    ax.fill_between(x, f, color=AZUL, alpha=0.12)
    mediana, media = np.exp(m), np.exp(m + s**2 / 2)
    ax.axvline(mediana, color="#191919", lw=1, ls="--")
    ax.axvline(media, color=NARANJA, lw=1.2)
    ax.text(mediana - 3, f.max() * 0.95, "mediana = 100", ha="right",
            fontsize=8.5)
    ax.text(media + 3, f.max() * 0.80, f"media = {media:.1f}",
            color="#191919", fontsize=8.5)
    ax.set_xlabel("precio al cabo de un año")
    ax.set_ylabel("densidad")
    ax.set_title("Distribución lognormal (volatilidad 40 %)")
    guardar(fig, "c15-lognormal")


@figura("c16")
def fig_lgn():
    rng = np.random.default_rng(4)
    n = np.arange(1, 2001)
    fig, ax = plt.subplots(figsize=(5.2, 2.8))
    for k, col in enumerate([AZUL, NARANJA, AQUA, VIOLETA, ROJO]):
        x = rng.integers(1, 7, size=n.size)
        ax.plot(n, np.cumsum(x) / n, color=col, lw=1.1)
    ax.axhline(3.5, color="#191919", lw=0.9, ls="--")
    ax.set_xscale("log")
    ax.set_ylim(1, 6)
    ax.set_xlabel("número de lanzamientos (escala log)")
    ax.set_ylabel("media acumulada")
    ax.set_title("Ley de los grandes números: un dado")
    guardar(fig, "c16-lgn")


@figura("c16")
def fig_tcl():
    from scipy import stats
    rng = np.random.default_rng(16)
    fig, axs = plt.subplots(1, 3, figsize=(6.2, 2.3), sharey=False)
    for ax, n in zip(axs, [1, 5, 30]):
        medias = rng.exponential(1.0, size=(20_000, n)).mean(axis=1)
        ax.hist(medias, bins=60, density=True, color=AZUL, alpha=0.8)
        x = np.linspace(medias.min(), medias.max(), 300)
        ax.plot(x, stats.norm.pdf(x, 1, 1 / np.sqrt(n)), color=NARANJA)
        ax.set_title(f"n = {n}")
        ax.set_yticks([])
        ax.grid(False)
    axs[0].set_ylabel("densidad")
    fig.tight_layout()
    guardar(fig, "c16-tcl")


@figura("c17")
def fig_intervalos():
    rng = np.random.default_rng(170)
    n, k = 40, 50
    datos = rng.normal(0, 1, size=(k, n))
    m = datos.mean(axis=1)
    ee = datos.std(axis=1, ddof=1) / np.sqrt(n)
    lo, hi = m - 1.96 * ee, m + 1.96 * ee
    falla = (lo > 0) | (hi < 0)
    fig, ax = plt.subplots(figsize=(5.6, 3.4))
    for i in range(k):
        col = ROJO if falla[i] else AZUL
        ax.plot([lo[i], hi[i]], [i, i], color=col, lw=2 if falla[i] else 1.2)
        ax.plot(m[i], i, "o", color=col, ms=2.5)
    ax.axvline(0, color="#191919", lw=1)
    ax.set_yticks([])
    ax.set_xlabel("intervalo de confianza al 95 % para la media")
    ax.set_title(f"{falla.sum()} de {k} intervalos no contienen la media real")
    guardar(fig, "c17-intervalos")


@figura("c18")
def fig_multiples():
    rng = np.random.default_rng(18)
    T = 5.0
    fig, ax = plt.subplots()
    for N, col in zip([1, 10, 100, 1000], [GRIS, AZUL, NARANJA, VIOLETA]):
        # El Sharpe estimado de una estrategia sin ventaja ~ N(0, 1/T)
        sr = rng.normal(0, 1 / np.sqrt(T), size=(4000, N)).max(axis=1)
        ax.hist(sr, bins=70, density=True, histtype="step", lw=1.6,
                color=col, label=f"N = {N}")
    ax.set_xlabel("Sharpe anual de la mejor de N estrategias")
    ax.set_ylabel("densidad")
    ax.set_title("La mejor de N estrategias sin ventaja (5 años)")
    ax.legend()
    guardar(fig, "c18-multiples")


@figura("c19")
def fig_regresion():
    rng = np.random.default_rng(13)
    n = 750
    x = rng.normal(0.0004, 0.01, n)
    y = 1.3 * x + rng.normal(0, 0.012, n)
    b, a = np.polyfit(x, y, 1)
    fig, ax = plt.subplots(figsize=(4.8, 3.2))
    ax.plot(x * 100, y * 100, "o", ms=2.5, color=AZUL, alpha=0.45)
    xs = np.linspace(x.min(), x.max(), 2)
    ax.plot(xs * 100, (a + b * xs) * 100, color=NARANJA, lw=2,
            label=f"recta MCO: pendiente {b:.2f}")
    ax.set_xlabel("rentabilidad del mercado (%)")
    ax.set_ylabel("rentabilidad de la acción (%)")
    ax.set_title("Beta de una acción")
    ax.legend(loc="upper left")
    guardar(fig, "c19-regresion")


@figura("c21")
def fig_pca():
    rng = np.random.default_rng(21)
    C = np.array([[1.0, 0.8], [0.8, 1.0]]) * 0.01**2
    X = rng.multivariate_normal([0, 0], C, size=1500)
    lam, V = np.linalg.eigh(np.cov(X, rowvar=False))
    fig, ax = plt.subplots(figsize=(4.2, 3.6))
    ax.plot(X[:, 0] * 100, X[:, 1] * 100, "o", ms=2, color=GRIS, alpha=0.5)
    for k, col in [(1, AZUL), (0, NARANJA)]:
        v = V[:, k] * np.sqrt(lam[k]) * 2.5 * 100
        ax.annotate("", v, -v, arrowprops=dict(arrowstyle="<->", color=col,
                                               lw=2))
    ax.text(2.2, 2.6, "1.er componente", color="#191919", fontsize=8.5)
    ax.text(-2.9, 1.3, "2.º componente", color="#191919", fontsize=8.5)
    ax.set_aspect("equal")
    ax.set_xlabel("rentabilidad del activo 1 (%)")
    ax.set_ylabel("rentabilidad del activo 2 (%)")
    ax.set_title("Componentes principales")
    guardar(fig, "c21-pca")


@figura("c22")
def fig_taylor():
    R = np.linspace(-0.6, 0.8, 400)
    fig, ax = plt.subplots(figsize=(5.2, 2.9))
    ax.plot(R * 100, np.log1p(R), color=AZUL, lw=2.2, label="$\\log(1+R)$")
    ax.plot(R * 100, R, color=GRIS, ls=":", label="1.er orden: $R$")
    ax.plot(R * 100, R - R**2 / 2, color=NARANJA, ls="--",
            label="2.º orden: $R - R^2/2$")
    ax.set_xlabel("R (%)")
    ax.set_title("Aproximaciones de Taylor del logaritmo")
    ax.legend(loc="upper left")
    guardar(fig, "c22-taylor")


@figura("c23")
def fig_frontera():
    vol = np.array([0.20, 0.25, 0.10, 0.15])
    corr = np.array([[1.0, 0.6, 0.1, 0.3], [0.6, 1.0, 0.2, 0.4],
                     [0.1, 0.2, 1.0, 0.1], [0.3, 0.4, 0.1, 1.0]])
    S = np.outer(vol, vol) * corr
    mu = np.array([0.07, 0.09, 0.03, 0.06])
    rf = 0.02
    Si = np.linalg.inv(S)
    uno = np.ones(4)
    A, B, C = uno @ Si @ uno, uno @ Si @ mu, mu @ Si @ mu
    objetivos = np.linspace(0.02, 0.11, 200)
    var = (A * objetivos**2 - 2 * B * objetivos + C) / (A * C - B**2)
    w_mv = Si @ uno / A
    w_t = Si @ (mu - rf) / (uno @ Si @ (mu - rf))
    fig, ax = plt.subplots(figsize=(5.2, 3.2))
    ax.plot(np.sqrt(var) * 100, objetivos * 100, color=AZUL,
            label="frontera eficiente")
    ax.plot(vol * 100, mu * 100, "o", color=GRIS, ms=6, label="activos")
    vt, mt = np.sqrt(w_t @ S @ w_t), w_t @ mu
    xs = np.linspace(0, 22, 2)
    ax.plot(xs, (rf + (mt - rf) / vt * xs / 100) * 100, color=NARANJA,
            ls="--", label="recta desde el activo sin riesgo")
    ax.plot(np.sqrt(w_mv @ S @ w_mv) * 100, w_mv @ mu * 100, "s",
            color="#191919", ms=6, label="mínima varianza")
    ax.plot(vt * 100, mt * 100, "D", color=NARANJA, ms=6, label="tangente")
    ax.set_xlim(0, 27)
    ax.set_ylim(1, 11)
    ax.set_xlabel("volatilidad (%)")
    ax.set_ylabel("rentabilidad esperada (%)")
    ax.set_title("Frontera eficiente de Markowitz")
    ax.legend(loc="lower right", fontsize=7.5)
    guardar(fig, "c23-frontera")


# ---------------------------------------------------------------- PARTE III
@figura("c26")
def fig_float():
    rng = np.random.default_rng(1)
    r = rng.normal(0.0003, 0.01, size=252 * 40)
    exacto = np.exp(np.cumsum(np.log1p(r)))
    v32 = np.cumprod((1 + r).astype(np.float32), dtype=np.float32)
    v64 = np.cumprod(1 + r)
    dias = np.arange(1, r.size + 1)
    fig, ax = plt.subplots(figsize=(5.2, 2.9))
    ax.plot(dias, np.abs(v32 / exacto - 1) + 1e-18, color=NARANJA,
            label="float32")
    ax.plot(dias, np.abs(v64 / exacto - 1) + 1e-18, color=AZUL,
            label="float64")
    ax.set_yscale("log")
    ax.set_ylim(1e-17, 1e-4)
    ax.set_xlabel("días encadenados")
    ax.set_ylabel("error relativo")
    ax.set_title("Error de redondeo acumulado")
    ax.legend(loc="upper left")
    guardar(fig, "c26-float")


@figura("c29")
def fig_anticipacion():
    rng = np.random.default_rng(29)
    r = rng.normal(0, 0.01, 2500)
    senal = (r > 0).astype(float)
    mal = np.cumprod(1 + senal * r)
    bien = np.cumprod(1 + np.r_[0, senal[:-1]] * r)
    fig, ax = plt.subplots(figsize=(5.2, 2.9))
    ax.plot(mal, color=ROJO, label="con anticipación (sin shift)")
    ax.plot(bien, color=AZUL, label="correcta (shift(1))")
    ax.set_yscale("log")
    ax.set_xlabel("días")
    ax.set_ylabel("valor (escala log)")
    ax.set_title("La misma regla con y sin anticipación")
    ax.legend(loc="upper left")
    guardar(fig, "c29-anticipacion")


@figura("c30")
def fig_escalas():
    rng = np.random.default_rng(300)
    r = rng.normal(0.09 / 252, 0.18 / np.sqrt(252), 252 * 30)
    v = 100 * np.exp(np.cumsum(r))
    anios = np.arange(r.size) / 252
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.2, 2.6))
    a1.plot(anios, v, color=AZUL, lw=1)
    a1.set_title("Escala lineal")
    a2.plot(anios, v, color=AZUL, lw=1)
    a2.set_yscale("log")
    a2.set_title("Escala logarítmica")
    for ax in (a1, a2):
        ax.set_xlabel("años")
    a1.set_ylabel("valor")
    fig.tight_layout()
    guardar(fig, "c30-escalas")


@figura("c30")
def fig_eje():
    nombres, vals = ["Fondo A", "Fondo B"], [8.1, 8.4]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.2, 2.6))
    for ax, ylim, t in [(a1, (7.95, 8.47), "Eje truncado (engaña)"),
                        (a2, (0, 9.5), "Eje desde cero")]:
        ax.bar(nombres, vals, color=[AZUL, NARANJA], width=0.55)
        ax.set_ylim(*ylim)
        ax.set_title(t)
        for i, v in enumerate(vals):
            ax.text(i, v, f"{v} %", ha="center", va="bottom", fontsize=8.5)
    a1.set_ylabel("rentabilidad anual (%)")
    fig.tight_layout()
    guardar(fig, "c30-eje")


@figura("c31")
def fig_semillas():
    fig, ax = plt.subplots(figsize=(5.2, 2.9))
    anios = np.arange(1, 2521) / 252
    for semilla, col in zip(range(5), [AZUL, NARANJA, AQUA, VIOLETA, ROJO]):
        rng = np.random.default_rng(semilla)
        r = rng.normal(0, 0.15 / np.sqrt(252), 2520)
        ax.plot(anios, np.exp(np.cumsum(r)), color=col, lw=1.1,
                label=f"semilla {semilla}")
    ax.axhline(1, color="#191919", lw=0.8, ls="--")
    ax.set_yscale("log")
    ax.set_ylim(0.3, 6)
    ax.set_xlabel("años")
    ax.set_ylabel("valor (escala log)")
    ax.set_title("Una estrategia sin ventaja, cinco semillas")
    ax.legend(ncol=3, fontsize=7.5, loc="upper left")
    guardar(fig, "c31-semillas")


# ----------------------------------------------------------------- PARTE IV
@figura("c33")
def fig_paseos():
    rng = np.random.default_rng(330)
    n = np.arange(1, 1001)
    fig, ax = plt.subplots(figsize=(5.2, 2.9))
    for col in [AZUL, NARANJA, AQUA, VIOLETA, ROJO]:
        ax.plot(n, rng.choice([-1, 1], size=1000).cumsum(), color=col, lw=1)
    ax.plot(n, 2 * np.sqrt(n), color="#191919", lw=1, ls="--",
            label="$\\pm 2\\sqrt{n}$")
    ax.plot(n, -2 * np.sqrt(n), color="#191919", lw=1, ls="--")
    ax.set_xlabel("pasos")
    ax.set_ylabel("posición")
    ax.set_title("Cinco paseos aleatorios")
    ax.legend(loc="upper left")
    guardar(fig, "c33-paseos")


@figura("c34")
def fig_difusion():
    rng = np.random.default_rng(34)
    X = rng.normal(0, 1, size=(5000, 1000)).cumsum(axis=1)
    t = np.unique(np.logspace(0, 3, 25).astype(int))
    fig, ax = plt.subplots(figsize=(5.0, 2.9))
    ax.plot(t, X[:, t - 1].std(axis=0), "o", color=AZUL, ms=5,
            label="desviación típica simulada")
    ax.plot(t, np.sqrt(t), color=NARANJA, label="$\\sigma\\sqrt{t}$")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("tiempo (pasos)")
    ax.set_ylabel("dispersión")
    ax.set_title("Ley de la difusión")
    ax.legend(loc="upper left")
    guardar(fig, "c34-difusion")


@figura("c35")
def fig_mbg():
    rng = np.random.default_rng(350)
    S0, mu, s, T, pasos = 100, 0.05, 0.40, 10, 2520
    t = np.linspace(0, T, pasos + 1)
    dt = T / pasos
    Z = rng.standard_normal((40, pasos))
    logS = np.log(S0) + np.cumsum((mu - s**2 / 2) * dt
                                  + s * np.sqrt(dt) * Z, axis=1)
    S = np.c_[np.full(40, S0), np.exp(logS)]
    fig, ax = plt.subplots(figsize=(5.2, 3.0))
    for tray in S:
        ax.plot(t, tray, color=GRIS, lw=0.5, alpha=0.6)
    ax.plot(t, S0 * np.exp(mu * t), color=NARANJA, lw=2,
            label="media $S_0e^{\\mu t}$")
    ax.plot(t, S0 * np.exp((mu - s**2 / 2) * t), color=AZUL, lw=2,
            label="mediana $S_0e^{(\\mu-\\sigma^2/2)t}$")
    ax.set_yscale("log")
    ax.set_xlabel("años")
    ax.set_ylabel("precio (escala log)")
    ax.set_title("Movimiento browniano geométrico ($\\mu$=5 %, $\\sigma$=40 %)")
    ax.legend(loc="lower left")
    guardar(fig, "c35-mbg")


@figura("c36")
def fig_calor():
    D, L, nx = 1.0, 10.0, 401
    x = np.linspace(-L, L, nx)
    dx = x[1] - x[0]
    dt = 0.4 * dx**2 / D
    t0 = 0.05
    u = np.exp(-x**2 / (4 * D * t0)) / np.sqrt(4 * np.pi * D * t0)
    t = t0
    fig, ax = plt.subplots(figsize=(5.2, 2.9))
    for objetivo, col in zip([0.25, 1.0, 4.0], [AZUL, NARANJA, AQUA]):
        while t < objetivo - 1e-12:
            u[1:-1] += D * dt / dx**2 * (u[2:] - 2 * u[1:-1] + u[:-2])
            t += dt
        ax.plot(x, u, color=col, label=f"t = {objetivo}")
        ex = np.exp(-x**2 / (4 * D * t)) / np.sqrt(4 * np.pi * D * t)
        ax.plot(x[::16], ex[::16], "o", color=col, ms=3.5)
    ax.set_xlim(-8, 8)
    ax.set_xlabel("posición x")
    ax.set_ylabel("u(x, t)")
    ax.set_title("Ecuación del calor: numérica (línea) y exacta (puntos)")
    ax.legend()
    guardar(fig, "c36-calor")


@figura("c37")
def fig_bs():
    from scipy.stats import norm
    K, r, s = 100, 0.05, 0.20
    S = np.linspace(60, 140, 400)
    fig, ax = plt.subplots(figsize=(5.2, 3.0))
    ax.plot(S, np.maximum(S - K, 0), color="#191919", lw=1, ls="--",
            label="al vencimiento")
    for T, col in zip([0.1, 0.5, 1.0, 2.0], [AZUL, NARANJA, AQUA, VIOLETA]):
        d1 = (np.log(S / K) + (r + s**2 / 2) * T) / (s * np.sqrt(T))
        C = S * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d1 - s * np.sqrt(T))
        ax.plot(S, C, color=col, label=f"T = {T} años")
    ax.set_xlabel("precio del subyacente S")
    ax.set_ylabel("precio de la call")
    ax.set_title("Black-Scholes: K = 100, r = 5 %, $\\sigma$ = 20 %")
    ax.legend(loc="upper left")
    guardar(fig, "c37-bs")


@figura("c38")
def fig_mc():
    from scipy.stats import norm
    S0, K, r, s, T = 100.0, 100.0, 0.05, 0.20, 1.0
    d1 = (np.log(S0 / K) + (r + s**2 / 2) * T) / (s * np.sqrt(T))
    exacto = S0 * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d1 - s * np.sqrt(T))

    def pago(z):
        ST = S0 * np.exp((r - s**2 / 2) * T + s * np.sqrt(T) * z)
        return np.exp(-r * T) * np.maximum(ST - K, 0)

    rng = np.random.default_rng(380)
    Ns = np.unique(np.logspace(2, 5, 13).astype(int))
    e_s, e_a = [], []
    for N in Ns:
        Z = rng.standard_normal((200, N))
        e_s.append(np.abs(pago(Z).mean(axis=1) - exacto).mean())
        Za = Z[:, : N // 2]
        anti = 0.5 * (pago(Za) + pago(-Za))
        e_a.append(np.abs(anti.mean(axis=1) - exacto).mean())
    fig, ax = plt.subplots(figsize=(5.0, 2.9))
    ax.plot(Ns, e_s, "o-", color=AZUL, ms=4, label="Monte Carlo simple")
    ax.plot(Ns, e_a, "s-", color=NARANJA, ms=4, label="variables antitéticas")
    ax.plot(Ns, 12 / np.sqrt(Ns), color=GRIS, ls=":", label="$\\propto 1/\\sqrt{N}$")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("número de simulaciones N")
    ax.set_ylabel("error absoluto medio")
    ax.set_title("Convergencia de Monte Carlo")
    ax.legend()
    guardar(fig, "c38-mc")


@figura("c39")
def fig_kelly():
    p = 0.55
    f = np.linspace(0, 0.32, 400)
    g = p * np.log1p(f) + (1 - p) * np.log1p(-f)
    fig, ax = plt.subplots(figsize=(5.2, 2.9))
    ax.plot(f, g * 1000, color=AZUL)
    ax.axhline(0, color="#191919", lw=0.8)
    ax.axvline(0.10, color=NARANJA, ls="--", lw=1)
    ax.text(0.104, -9, "Kelly: f* = 0.10", fontsize=8.5)
    ax.axvline(0.05, color=GRIS, ls=":", lw=1)
    ax.text(0.053, -4, "medio Kelly", fontsize=8.5, color="#666666")
    ax.set_xlabel("fracción del capital apostada f")
    ax.set_ylabel("crecimiento por apuesta (×1000)")
    ax.set_title("Tasa de crecimiento con p = 0.55")
    guardar(fig, "c39-kelly")


@figura("c40")
def fig_mp():
    rng = np.random.default_rng(40)
    N, T = 200, 400
    q = N / T
    lam = np.linalg.eigvalsh(np.corrcoef(rng.standard_normal((T, N)),
                                         rowvar=False))
    lm, lM = (1 - np.sqrt(q))**2, (1 + np.sqrt(q))**2
    x = np.linspace(lm, lM, 400)
    dens = np.sqrt(np.maximum((lM - x) * (x - lm), 0)) / (2 * np.pi * q * x)
    fig, ax = plt.subplots(figsize=(5.2, 2.9))
    ax.hist(lam, bins=40, density=True, color=AZUL, alpha=0.75,
            label="valores propios simulados")
    ax.plot(x, dens, color=NARANJA, lw=2, label="Marčenko-Pastur")
    ax.axvline(1, color="#191919", ls=":", lw=1)
    ax.text(1.04, dens.max() * 0.55, "valor\nverdadero = 1", fontsize=8.5)
    ax.set_xlabel("valor propio")
    ax.set_ylabel("densidad")
    ax.set_title("Espectro de una matriz de correlación de ruido (q = 0.5)")
    ax.set_ylim(0, dens.max() * 1.35)
    ax.legend(loc="upper right")
    guardar(fig, "c40-mp")


@figura("c41")
def fig_garch():
    rng = np.random.default_rng(41)
    n, omega, a, b = 2500, 1e-6, 0.08, 0.91
    r = np.zeros(n)
    s2 = omega / (1 - a - b)
    for t in range(n):
        r[t] = np.sqrt(s2) * rng.standard_normal()
        s2 = omega + a * r[t]**2 + b * s2
    iid = rng.normal(0, r.std(), n)
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(5.8, 3.4), sharex=True,
                                 sharey=True)
    a1.plot(r * 100, color=AZUL, lw=0.5)
    a1.set_title("GARCH(1,1): la volatilidad se agrupa")
    a2.plot(iid * 100, color=GRIS, lw=0.5)
    a2.set_title("Normal i.i.d. con la misma varianza")
    a2.set_xlabel("días")
    for ax in (a1, a2):
        ax.set_ylabel("r (%)")
    fig.tight_layout()
    guardar(fig, "c41-garch")


# ---------------------------------------------------------------- PARTE V

@figura("c42")
def fig_vol():
    rng = np.random.default_rng(42)
    n, omega, a, b = 3000, 2e-6, 0.09, 0.90
    r, s2_real = np.zeros(n), np.zeros(n)
    s2 = omega / (1 - a - b)
    for t in range(n):
        s2_real[t] = s2
        r[t] = np.sqrt(s2) * rng.standard_normal()
        s2 = omega + a * r[t]**2 + b * s2
    vol_real = np.sqrt(s2_real * 252)
    v60 = np.full(n, np.nan)
    for t in range(60, n):
        v60[t] = r[t - 60:t].std(ddof=1) * np.sqrt(252)
    vew = np.full(n, np.nan)
    s = r[:60].var()
    for t in range(60, n):
        vew[t] = np.sqrt(s * 252)
        s = 0.94 * s + 0.06 * r[t]**2
    t0, t1 = 1500, 2300
    x = np.arange(t0, t1)
    fig, ax = plt.subplots()
    ax.plot(x, vol_real[t0:t1] * 100, color="#191919", lw=1.4,
            label="real")
    ax.plot(x, v60[t0:t1] * 100, color=NARANJA, lw=1.2,
            label="ventana 60 días")
    ax.plot(x, vew[t0:t1] * 100, color=AZUL, lw=1.2, label="EWMA 0.94")
    ax.set_xlabel("día")
    ax.set_ylabel("volatilidad anual (%)")
    ax.set_title("La ventana fija llega tarde; EWMA sigue mejor a la real")
    ax.legend(loc="upper left", ncol=3)
    ax.set_ylim(0, ax.get_ylim()[1] * 1.15)
    guardar(fig, "c42-vol")


@figura("c43")
def fig_var():
    rng = np.random.default_rng(43)
    nu = 3
    r = rng.standard_t(nu, 50000) * 0.01 * np.sqrt((nu - 2) / nu) * 100
    var = -np.quantile(r, 0.01)
    es = -r[r <= -var].mean()
    fig, ax = plt.subplots(figsize=(5.4, 2.9))
    bins = np.linspace(-8, 6, 113)
    cola = r[r <= -var]
    ax.hist(r[r > -var], bins=bins, color=AZUL, alpha=0.75,
            label="días normales")
    ax.hist(cola, bins=bins, color=ROJO, alpha=0.9, label="peor 1 %")
    ax.axvline(-var, color="#191919", lw=1.2)
    ax.axvline(-es, color="#191919", lw=1.2, ls="--")
    ax.set_yscale("log")
    ax.set_ylim(0.8, 2e4)
    ax.text(-var + 0.12, 2500, f"VaR 99 %\n{var:.1f} %", fontsize=8.5)
    ax.text(-es - 0.12, 2500, f"ES 99 %\n{es:.1f} %", fontsize=8.5,
            ha="right")
    ax.set_xlabel("rentabilidad diaria (%)")
    ax.set_ylabel("días (escala log.)")
    ax.set_title("t de Student con 3 grados de libertad, volatilidad 1 %")
    ax.set_xlim(-8, 6)
    ax.legend(loc="upper right")
    guardar(fig, "c43-var")


@figura("c44")
def fig_drawdown():
    rng = np.random.default_rng(44)
    r = rng.normal(0.5 * 0.15 / 252, 0.15 / np.sqrt(252), 252 * 10)
    v = np.cumprod(1 + r)
    dd = v / np.maximum.accumulate(v) - 1
    t = np.arange(len(r)) / 252
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(5.6, 3.6), sharex=True,
                                 gridspec_kw={"height_ratios": [3, 2]})
    a1.plot(t, v, color=AZUL, lw=1.1)
    a1.plot(t, np.maximum.accumulate(v), color=GRIS, lw=0.9, ls="--")
    a1.set_yscale("log")
    a1.set_yticks([1, 1.5, 2, 2.5])
    a1.set_yticklabels(["1", "1.5", "2", "2.5"])
    a1.minorticks_off()
    a1.set_ylabel("valor")
    a1.set_title("Valor (línea discontinua: máximo alcanzado)")
    a2.fill_between(t, dd * 100, 0, color=ROJO, alpha=0.6, lw=0)
    a2.set_ylabel("caída (%)")
    a2.set_xlabel("años")
    a2.set_title("Caída desde el máximo")
    fig.tight_layout()
    guardar(fig, "c44-drawdown")


@figura("c45")
def fig_diversificacion():
    sigma = 0.30
    N = np.arange(1, 101)
    fig, ax = plt.subplots(figsize=(5.4, 2.9))
    for rho, c in [(0.0, AZUL), (0.2, NARANJA), (0.5, VIOLETA)]:
        v = np.sqrt(sigma**2 / N + (1 - 1 / N) * rho * sigma**2) * 100
        ax.plot(N, v, color=c, label=f"ρ = {rho}")
        ax.axhline(sigma * np.sqrt(rho) * 100, color=c, lw=0.8, ls=":")
    ax.set_xscale("log")
    ax.set_xlabel("número de activos (escala log.)")
    ax.set_ylabel("volatilidad de la cartera (%)")
    ax.set_title("La diversificación elimina el riesgo propio, no el común")
    ax.set_ylim(0, 32)
    ax.legend(loc="upper right")
    guardar(fig, "c45-diversificacion")


@figura("c47")
def fig_sobreajuste():
    rng = np.random.default_rng(47)
    n = 252 * 20
    r = rng.normal(0, 0.01, n)
    p = np.cumprod(1 + r)
    mitad = n // 2
    cs = np.concatenate([[0], np.cumsum(p)])

    def media(k):
        m = np.full(n, np.nan)
        m[k - 1:] = (cs[k:] - cs[:-k]) / k
        return m

    def sr(x):
        x = x[~np.isnan(x)]
        return x.mean() / x.std(ddof=1) * np.sqrt(252)

    res = []
    for corta in range(5, 105, 5):
        for larga in range(corta + 20, corta + 220, 20):
            d = media(corta) - media(larga)
            s = np.sign(d)
            pos = np.concatenate([[np.nan], s[:-1]])
            neto = pos * r
            res.append((sr(neto[:mitad]), sr(neto[mitad:])))
    res = np.array(res)
    i = res[:, 0].argmax()
    fig, ax = plt.subplots(figsize=(5.0, 3.2))
    ax.scatter(res[:, 0], res[:, 1], s=12, color=AZUL, alpha=0.6,
               label="variantes")
    ax.scatter(res[i, 0], res[i, 1], s=70, marker="D", color=NARANJA,
               edgecolor="white", zorder=3, label="la elegida")
    ax.axhline(0, color="#666666", lw=0.8)
    ax.axvline(0, color="#666666", lw=0.8)
    ax.set_xlabel("Sharpe dentro de muestra (años 1–10)")
    ax.set_ylabel("Sharpe fuera de muestra\n(años 11–20)")
    ax.set_title("200 variantes sobre un paseo aleatorio")
    ax.legend(loc="lower left")
    guardar(fig, "c47-sobreajuste")


@figura("c48")
def fig_kelly_riqueza():
    rng = np.random.default_rng(48)
    sr, sigma, anios, n_sim = 0.4, 0.15, 30, 2000
    mu = sr * sigma
    fk = mu / sigma**2
    t = np.arange(1, 252 * anios + 1) / 252
    fig, ax = plt.subplots()
    for nombre, f, c in [("Kelly", fk, NARANJA), ("medio Kelly", fk / 2, AZUL)]:
        r = rng.normal(mu / 252, sigma / np.sqrt(252), (n_sim, 252 * anios))
        lw = np.cumsum(np.log1p(f * r), axis=1)
        p5, p50, p95 = np.percentile(lw, [5, 50, 95], axis=0)
        ax.fill_between(t, np.exp(p5), np.exp(p95), color=c, alpha=0.15,
                        lw=0)
        ax.plot(t, np.exp(p50), color=c, label=f"{nombre} (f = {f:.2f})")
    ax.axhline(1, color="#666666", lw=0.8)
    ax.set_yscale("log")
    ax.set_xlabel("años")
    ax.set_ylabel("riqueza (inicial = 1)")
    ax.set_title("Mediana y percentiles 5–95 de 2000 simulaciones")
    ax.legend(loc="upper left")
    guardar(fig, "c48-kelly")
