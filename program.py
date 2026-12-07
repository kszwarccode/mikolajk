import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.path import Path
import matplotlib.colors as mcolors
import random
import numpy as np

# Konfiguracja strony Streamlit
st.set_page_config(page_title="Magiczny Mikołaj", page_icon="🎅", layout="centered")

st.title("Magiczny Kreator Świętego Mikołaja")
st.write("Dostosuj wygląd Świętego Mikołaja za pomocą panelu bocznego po lewej stronie!")

# --- PANEL BOCZNY (Sidebar) ---
st.sidebar.header("Ustawienia wyglądu")

# 1. Wybór koloru skóry
kolor_skory = st.sidebar.color_picker("Kolor skóry", "#FFD1B3")

# 2. Wybór koloru stroju
kolor_stroju = st.sidebar.color_picker("Kolor stroju (czerwony domyślnie)", "#D62828")

# Generowanie ciemniejszego odcienia do krawędzi stroju
try:
    rgb = mcolors.to_rgb(kolor_stroju)
    # Przyciemnienie o 30% na potrzeby obramowania
    kolor_stroju_ciemny = mcolors.to_hex([c * 0.7 for c in rgb])
except:
    kolor_stroju_ciemny = "#8F1D1D"

# 3. Czy Mikołaj ma mieć brodę?
ma_brode = st.sidebar.checkbox("Puszysta broda", value=True)


def narysuj_tlo_i_snieg(ax, liczba_platkow=200):
    gradient = np.linspace(0, 1, 256).reshape(1, -1)
    cmap_tlo = mcolors.LinearSegmentedColormap.from_list("nocne_niebo", ["#000005", "#0D1B2A"])
    ax.imshow(gradient, aspect="auto", cmap=cmap_tlo, extent=[0, 10, 0, 10], zorder=0)

    poswiata_ksiezyca = patches.Circle(
        (8.5, 8.5), radius=0.65, facecolor="#FFFACD", edgecolor="none", alpha=0.28, zorder=1
    )
    ksiezyc = patches.Circle(
        (8.5, 8.5), radius=0.45, facecolor="#FFFACD", edgecolor="none", zorder=1
    )
    ax.add_patch(poswiata_ksiezyca)
    ax.add_patch(ksiezyc)

    zaspa = patches.FancyBboxPatch(
        (-0.5, -0.5),
        width=11.0,
        height=2.4,
        boxstyle="round,pad=0.1,rounding_size=0.8",
        facecolor="#F8FAFC",
        edgecolor="#CBD5E1",
        linewidth=1,
        zorder=2,
    )
    ax.add_patch(zaspa)

    elementy_lodowe = [
        (1.2, 0.85, 1.9, 0.45, -4, "#BAE6FD", 0.65, "elipsa"),
        (3.4, 0.45, 2.3, 0.38, 3, "#7DD3FC", 0.55, "elipsa"),
        (6.2, 0.90, 2.1, 0.42, -2, "#E0F2FE", 0.75, "elipsa"),
        (8.6, 0.60, 1.8, 0.36, 5, "#93C5FD", 0.50, "elipsa"),
        (2.1, 1.35, 0.65, 0.22, 12, "#E0F2FE", 0.80, "romb"),
        (7.4, 1.30, 0.75, 0.24, -10, "#BAE6FD", 0.75, "romb"),
    ]

    for lx, ly, szer, wys, kat, kolor_lodu, alfa_lodu, ksztalt in elementy_lodowe:
        if ksztalt == "romb":
            tafla = patches.Polygon(
                [
                    [lx - szer / 2, ly],
                    [lx, ly + wys / 2],
                    [lx + szer / 2, ly],
                    [lx, ly - wys / 2],
                ],
                closed=True,
                facecolor=kolor_lodu,
                edgecolor="#7DD3FC",
                linewidth=0.9,
                alpha=alfa_lodu,
                zorder=2,
            )
        else:
            tafla = patches.Ellipse(
                (lx, ly),
                width=szer,
                height=wys,
                angle=kat,
                facecolor=kolor_lodu,
                edgecolor="#93C5FD",
                linewidth=0.8,
                alpha=alfa_lodu,
                zorder=2,
            )
        ax.add_patch(tafla)

    random.seed(2023)

    for _ in range(liczba_platkow):
        x = random.uniform(0, 10)
        y = random.uniform(1.5, 10)
        rozmiar = random.uniform(10, 65)

        if rozmiar > 45:
            kolor = "#FFFFFF"
            alfa = 0.85
            marker = "*"
        elif rozmiar > 25:
            kolor = "#E0F2FE"
            alfa = 0.65
            marker = "o"
        else:
            kolor = "#FFFFFF"
            alfa = 0.45
            marker = "."

        ax.scatter(
            x,
            y,
            s=rozmiar,
            color=kolor,
            alpha=alfa,
            marker=marker,
            edgecolors="none",
            zorder=3,
        )


def narysuj_czapke(ax, cx, cy, opadajaca=True):
    if opadajaca:
        kierunek = 1.0
    else:
        kierunek = -1.0

    lewy_rog = (cx - kierunek * 0.86, cy + 0.56)
    prawy_rog = (cx + kierunek * 0.86, cy + 0.56)
    czubek = (cx + kierunek * 2.15, cy + 0.68)

    sciezka_czapki = Path(
        [
            lewy_rog,
            (cx - kierunek * 0.45, cy + 2.45),
            (cx + kierunek * 1.35, cy + 2.55),
            czubek,
            (cx + kierunek * 1.75, cy + 1.45),
            (cx + kierunek * 1.15, cy + 1.15),
            prawy_rog,
            lewy_rog,
        ],
        [
            Path.MOVETO,
            Path.CURVE4,
            Path.CURVE4,
            Path.CURVE4,
            Path.CURVE4,
            Path.CURVE4,
            Path.CURVE4,
            Path.CLOSEPOLY,
        ],
    )

    czapka = patches.PathPatch(
        sciezka_czapki,
        facecolor=kolor_stroju,
        edgecolor=kolor_stroju_ciemny,
        linewidth=2.2,
        zorder=5,
    )
    ax.add_patch(czapka)

    obszycie_baza = patches.FancyBboxPatch(
        (cx - 1.08, cy + 0.34),
        width=2.16,
        height=0.40,
        boxstyle="round,pad=0.05,rounding_size=0.20",
        facecolor="#FFFFFF",
        edgecolor="#CBD5E1",
        linewidth=1.5,
        zorder=6,
    )
    ax.add_patch(obszycie_baza)

    for dx_futerka in (-0.84, -0.42, 0.0, 0.42, 0.84):
        futerko = patches.Circle(
            (cx + dx_futerka, cy + 0.58),
            radius=0.23,
            facecolor="#FFFFFF",
            edgecolor="#CBD5E1",
            linewidth=1.2,
            zorder=6,
        ) 
        ax.add_patch(futerko)

    pompon = patches.Circle(
        (czubek[0] + kierunek * 0.14, czubek[1] - 0.12),
        radius=0.38,
        facecolor="#FFFFFF",
        edgecolor="#CBD5E1",
        linewidth=1.6,
        zorder=6,
    )
    ax.add_patch(pompon)


def narysuj_twarz_i_brode(ax, cx, cy):
    glowa = patches.Circle(
        (cx, cy),
        radius=0.85,
        facecolor=kolor_skory,
        edgecolor="#E0A989",
        linewidth=1.5,
        zorder=4,
    )
    ax.add_patch(glowa)

    for dx in (-0.30, 0.30):
        oko = patches.Circle((cx + dx, cy + 0.12), radius=0.07, facecolor="#1E1E1E", zorder=6)
        rumieniec = patches.Circle(
            (cx + dx * 1.45, cy - 0.05),
            radius=0.12,
            facecolor="#FF8FA3",
            edgecolor="none",
            alpha=0.5,
            zorder=5,
        )
        ax.add_patch(oko)
        ax.add_patch(rumieniec)

    # Obliczanie ciemniejszego koloru nosa względem koloru skóry
    try:
        rgb_skora = mcolors.to_rgb(kolor_skory)
        kolor_nosa = mcolors.to_hex([max(0, c - 0.1) for c in rgb_skora])
    except:
        kolor_nosa = "#F4A28C"

    nos = patches.Circle(
        (cx, cy - 0.05), radius=0.12, facecolor=kolor_nosa, edgecolor="none", zorder=6
    ) 
    ax.add_patch(nos)

    if ma_brode:
        elementy_brody = [ 
            (cx, cy - 0.85, 0.55),
            (cx - 0.45, cy - 0.72, 0.48),
            (cx + 0.45, cy - 0.72, 0.48),
            (cx - 0.65, cy - 0.35, 0.40),
            (cx + 0.65, cy - 0.35, 0.40),
            (cx - 0.25, cy - 1.15, 0.45),
            (cx + 0.25, cy - 1.15, 0.45),
        ]
        for bx, by, promien in elementy_brody:
            broda_czesc = patches.Circle(
                (bx, by),
                radius=promien,
                facecolor="#FFFFFF",
                edgecolor="#DCE3EC",
                linewidth=1.2,
                zorder=5,
            )
            ax.add_patch(broda_czesc)

        for dx, kat in [(-0.28, -15), (0.28, 15)]:
            was = patches.Ellipse(
                (cx + dx, cy - 0.32),
                width=0.62,
                height=0.22,
                angle=kat,
                facecolor="#FFFFFF",
                edgecolor="#DCE3EC",
                linewidth=1.2,
                zorder=6,
            )
            ax.add_patch(was)


def narysuj_reke(ax, cx, cy, strona="lewa"):
    if strona == "lewa":
        kierunek = -1
    else:
        kierunek = 1

    bark_wew_x = cx + kierunek * 0.90
    bark_zew_x = cx + kierunek * 1.32
    bark_y = cy - 0.95

    nadgarstek_zew_x = cx + kierunek * 1.82
    nadgarstek_wew_x = cx + kierunek * 1.36
    nadgarstek_y = cy - 1.95

    rekaw = patches.Polygon(
        [
            [bark_wew_x, bark_y],
            [bark_zew_x, bark_y],
            [nadgarstek_zew_x, nadgarstek_y],
            [nadgarstek_wew_x, nadgarstek_y],
        ],
        closed=True,
        facecolor=kolor_stroju,
        edgecolor=kolor_stroju_ciemny,
        linewidth=1.8,
        zorder=2,
    )
    ax.add_patch(rekaw)

    bark_okrag = patches.Circle(
        (cx + kierunek * 1.12, bark_y - 0.05),
        radius=0.28,
        facecolor=kolor_stroju,
        edgecolor=kolor_stroju_ciemny,
        linewidth=1.5,
        zorder=2,
    )
    ax.add_patch(bark_okrag)

    srodek_mankietu_x = (nadgarstek_wew_x + nadgarstek_zew_x) / 2
    mankiet = patches.Ellipse(
        (srodek_mankietu_x, nadgarstek_y - 0.05),
        width=0.58,
        height=0.26,
        angle=kierunek * -18,
        facecolor="#FFFFFF",
        edgecolor="#D0D7DE",
        linewidth=1.3,
        zorder=4,
    )
    ax.add_patch(mankiet)

    # Rękawica dostosowana do koloru stroju (lub ciemniejszego odcienia)
    dlon_x = srodek_mankietu_x + kierunek * 0.08
    dlon_y = nadgarstek_y - 0.34
    dlon = patches.Ellipse(
        (dlon_x, dlon_y),
        width=0.44,
        height=0.48,
        angle=kierunek * -12,
        facecolor=kolor_stroju_ciemny,
        edgecolor="#7A0C12",
        linewidth=1.4,
        zorder=3,
    )
    ax.add_patch(dlon)

    kciuk = patches.Ellipse(
        (dlon_x - kierunek * 0.16, dlon_y + 0.04),
        width=0.22,
        height=0.32,
        angle=kierunek * 28,
        facecolor=kolor_stroju_ciemny,
        edgecolor="#7A0C12",
        linewidth=1.3,
        zorder=3,
    )
    ax.add_patch(kciuk)


def narysuj_czerwony_stroj(ax, cx, cy, ma_pas=True):
    brzuch = patches.FancyBboxPatch(
        (cx - 1.32, cy - 2.88),
        width=2.64,
        height=1.96,
        boxstyle="round,pad=0.04,rounding_size=0.65",
        facecolor=kolor_stroju,
        edgecolor=kolor_stroju_ciemny,
        linewidth=2,
        zorder=3,
    )
    ax.add_patch(brzuch)

    obszycie_pionowe = patches.Rectangle(
        (cx - 0.14, cy - 2.88),
        width=0.28,
        height=1.96,
        facecolor="#FFFFFF",
        edgecolor="#D0D7DE",
        linewidth=1,
        zorder=3,
    )
    ax.add_patch(obszycie_pionowe)

    if ma_pas:
        pas = patches.Rectangle(
            (cx - 1.30, cy - 2.05),
            width=2.60,
            height=0.34,
            facecolor="#222222",
            edgecolor="#000000",
            linewidth=1.2,
            zorder=4,
        )
        klamra = patches.Rectangle(
            (cx - 0.25, cy - 2.10),
            width=0.50,
            height=0.44,
            facecolor="#F4C430",
            edgecolor="#B8860B",
            linewidth=1.5,
            zorder=5,
        )
        ax.add_patch(pas)
        ax.add_patch(klamra)

    narysuj_reke(ax, cx, cy, strona="lewa")
    narysuj_reke(ax, cx, cy, strona="prawa")

    for nx in (cx - 0.55, cx + 0.55):
        noga = patches.Rectangle(
            (nx - 0.28, cy - 3.65),
            width=0.56,
            height=0.80,
            facecolor=kolor_stroju,
            edgecolor=kolor_stroju_ciemny,
            linewidth=1.5,
            zorder=2,
        )
        but = patches.FancyBboxPatch(
            (nx - 0.35, cy - 3.95),
            width=0.75,
            height=0.35,
            boxstyle="round,pad=0.03,rounding_size=0.12",
            facecolor="#1F242D",
            edgecolor="#000000",
            linewidth=1.5,
            zorder=3,
        )
        ax.add_patch(noga)
        ax.add_patch(but)


def narysuj_worek_prezentow(ax, wx, wy, przewiazany=True):
    worek = patches.Ellipse(
        (wx, wy),
        width=1.85,
        height=2.25,
        angle=-8,
        facecolor="#A47148",
        edgecolor="#6F4518",
        linewidth=2,
        zorder=3,
    )
    ax.add_patch(worek)

    falda = patches.Arc(
        (wx + 0.05, wy - 0.05),
        width=1.25,
        height=1.50,
        angle=-8,
        theta1=200,
        theta2=330,
        color="#7F5539",
        linewidth=1.8,
        zorder=4,
    )
    ax.add_patch(falda)

    if przewiazany:
        szarfa = patches.FancyBboxPatch(
            (wx - 0.32, wy + 0.92),
            width=0.64,
            height=0.22,
            boxstyle="round,pad=0.02,rounding_size=0.08",
            facecolor="#582F0E",
            edgecolor="#3B1F08",
            linewidth=1.2,
            zorder=4,
        )
        gora_worka = patches.Ellipse(
            (wx + 0.02, wy + 1.18),
            width=0.82,
            height=0.32,
            angle=-8,
            facecolor="#9C6644",
            edgecolor="#6F4518",
            linewidth=1.6,
            zorder=3,
        )
        ax.add_patch(szarfa)
        ax.add_patch(gora_worka)


# --- GENEROWANIE I RYSOWANIE SCENY ---
fig, ax = plt.subplots(figsize=(8, 8))

mikolaj_x = 3.6
mikolaj_y = 5.4

narysuj_tlo_i_snieg(ax, liczba_platkow=200)
narysuj_czerwony_stroj(ax, mikolaj_x, mikolaj_y, ma_pas=True)
narysuj_twarz_i_brode(ax, mikolaj_x, mikolaj_y)
narysuj_czapke(ax, mikolaj_x, mikolaj_y, opadajaca=True)
narysuj_worek_prezentow(ax, wx=5.45, wy=2.45, przewiazany=True)

ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.set_aspect("equal")
ax.axis("off")
ax.set_title(
    "Magiczna Noc Świętego Mikołaja",
    fontsize=18,
    fontweight="bold",
    color="white",
    pad=20,
)

plt.tight_layout()

# Wyświetlenie rysunku w Streamlit
st.pyplot(fig)
