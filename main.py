from scraper_instagram import InstagramScraper
import pandas as pd
import time
import random


if __name__ == "__main__":

    # ------------------------------------------------------------
    # 1️⃣ TUS CREDENCIALES (COPIADAS DE DEVTOOLS)
    # ------------------------------------------------------------
    MIS_COOKIES = "sessionid=79721711591%3AswqLpzcUBEhdng%3A13%3AAYj3-zTDmCrjh8MGxhbxq9ylWBeLDMfdpSLJTf_pEg; ds_user_id= 79721711591; csrftoken=ocfZiovWiUozsQKoFXCLXT37K04mP7q6"
    MI_CSRF = "ocfZiovWiUozsQKoFXCLXT37K04mP7q6"

    # ------------------------------------------------------------
    # 2️⃣ USUARIO OBJETIVO
    # ------------------------------------------------------------
    OBJETIVO = "alondra_cgp"

    # ------------------------------------------------------------
    # 3️⃣ CREAR INSTANCIA DEL SCRAPER
    # ------------------------------------------------------------
    scraper = InstagramScraper(
        raw_cookie=MIS_COOKIES,
        csrf_token=MI_CSRF
    )

    print(f"\n🚀 Iniciando análisis de: {OBJETIVO}\n")

    # ------------------------------------------------------------
    # 4️⃣ OBTENER PERFIL DEL OBJETIVO
    # ------------------------------------------------------------
    perfil_objetivo = scraper.obtener_perfil(OBJETIVO)

    if not perfil_objetivo:
        print("❌ No se pudo obtener el perfil.")
        exit()

    id_objetivo = perfil_objetivo["id"]
    print(f"✅ ID del usuario encontrado: {id_objetivo}")

    # ------------------------------------------------------------
    # 5️⃣ OBTENER LISTA DE SEGUIDORES
    # ------------------------------------------------------------
    seguidores = scraper.obtener_lista_seguidores(
        id_objetivo,
        cantidad_minima=100   # Cambia el número si quieres más
    )

    print(f"✅ Se encontraron {len(seguidores)} seguidores.\n")

    # ------------------------------------------------------------
    # 6️⃣ RECOLECTAR DATOS DE CADA SEGUIDOR
    # ------------------------------------------------------------
    datos_recolectados = []
    contador = 1

    for username_seguidor in seguidores:

        print(f"[{contador}/{len(seguidores)}] Analizando {username_seguidor}...")

        perfil = scraper.obtener_perfil(username_seguidor)

        if perfil:
            datos_recolectados.append(perfil)

        contador += 1

        # Pausa anti-bloqueo
        time.sleep(random.uniform(2, 4))

    # ------------------------------------------------------------
    # 7️⃣ GUARDAR EN CSV
    # ------------------------------------------------------------
    if datos_recolectados:

        df = pd.DataFrame(datos_recolectados)

        nombre_archivo = f"datos_{OBJETIVO}.csv"
        df.to_csv(nombre_archivo, index=False, encoding="utf-8")

        print(f"\n✅ Datos guardados correctamente en {nombre_archivo}")

    else:
        print("⚠️ No se recolectaron datos suficientes.")
