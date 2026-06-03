import geopandas as gpd
import matplotlib.pyplot as plt
import pandas as pd
import os

# CONFIGURAÇÕES
SHAPEFILE_PATH = "biomas/wwf_terr_ecos.shp"
OUTPUT_PATH = "resultados/mapa_biomas.png"

# IDENTIFICAR COLUNA DE BIOMA
def get_biome_column(gdf):
    possible_name_cols = ["BIOME_NAME", "BIOME_NM", "BIOME_DESC"]

    for col in possible_name_cols:
        if col in gdf.columns:
            print(f"Usando coluna existente: {col}")
            return col

    if "BIOME" in gdf.columns:
        try:
            biomes = pd.read_csv("biomes.csv")
            gdf_merged = gdf.merge(biomes, on="BIOME", how="left")

            if "BIOME_NAME" in gdf_merged.columns:
                print("Usando mapeamento externo (CSV)")
                gdf["BIOME_NAME"] = gdf_merged["BIOME_NAME"]
                return "BIOME_NAME"

        except FileNotFoundError:
            print("CSV não encontrado, usando código numérico")

    print("Usando coluna BIOME (numérica)")
    return "BIOME"

# FUNÇÃO DE PLOT
def plot_biome_map(gdf, biome_col, output_path):
    # Criar pasta se não existir
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    # Criar figura com fundo elegante
    fig, ax = plt.subplots(figsize=(24, 16), facecolor="#f5f5f5")
    ax.set_facecolor("#e6f2ff")  # oceano azul claro

    # Plot do mapa
    gdf.plot(
        column=biome_col,
        categorical=True,
        legend=True,
        cmap="Set3",
        linewidth=0.2,
        edgecolor="#333333",
        alpha=0.9,
        ax=ax,
        legend_kwds={
            "title": "Biomas",
            "loc": "lower left",
            "bbox_to_anchor": (1, 0),
            "frameon": True
        }
    )

    # Título estilizado
    ax.set_title(
        "Biomas do Mundo (WWF)",
        fontsize=20,
        fontweight="bold",
        pad=20
    )

    # Remover eixos
    ax.set_axis_off()

    # Ajustar enquadramento do mundo
    ax.set_xlim(-180, 180)
    ax.set_ylim(-60, 85)

    # Layout e exportação
    plt.tight_layout()
    plt.savefig(output_path, dpi=600, bbox_inches="tight")
    plt.close()

    print(f"Mapa salvo em {output_path}")

# MAIN
def main():
    # Carregar dados
    gdf = gpd.read_file(SHAPEFILE_PATH)

    # Garantir projeção padrão
    gdf = gdf.to_crs(epsg=4326)

    # Identificar coluna de bioma
    biome_col = get_biome_column(gdf)

    # Simplificar geometria
    # gdf["geometry"] = gdf["geometry"].simplify(0.05, preserve_topology=True)

    # Gerar mapa
    plot_biome_map(gdf, biome_col, OUTPUT_PATH)

if __name__ == "__main__":
    main()