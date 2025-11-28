import speedtest
import time
import sys

def bytes_para_mb(bytes_val):
    """Converte bytes para Megabytes (MB)."""
    return round(bytes_val / 1024 / 1024, 2)

def medir_velocidade():
    """Realiza o teste de velocidade da internet."""
    print("Iniciando teste de velocidade...")
    print("-" * 30)
    
    try:
        st = speedtest.Speedtest()
        
        print("Buscando o melhor servidor...")
        st.get_best_server()
        print(f"Servidor encontrado: {st.results.server['name']}, {st.results.server['country']}")
        
        print("Iniciando teste de download...")
        download_speed_bytes = st.download()
        
        print("Iniciando teste de upload...")
        upload_speed_bytes = st.upload()
        
        ping_ms = st.results.ping

        print("-" * 30)
        print("Resultados do Teste de Velocidade:")
        print(f"Ping:     {ping_ms:.2f} ms")
        print(f"Download: {bytes_para_mb(download_speed_bytes)} Mbps")
        print(f"Upload:   {bytes_para_mb(upload_speed_bytes)} Mbps")
        print("-" * 30)

    except speedtest.SpeedtestException as e:
        print(f"Ocorreu um erro durante o teste: {e}")
    except Exception as e:
        print(f"Um erro inesperado ocorreu: {e}")

if __name__ == "__main__":
    try:
        medir_velocidade()
    finally:
        # Se o script foi empacotado como um executável (PyInstaller),
        # aguarda o usuário pressionar Enter para evitar que a janela feche imediatamente.
        if getattr(sys, "frozen", False):
            try:
                input("\nPressione Enter para sair...")
            except Exception:
                pass

    #pip install speedtest-cli
    #conda install -c conda-forge speedtest-cli
   