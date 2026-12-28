# Sentinel v2 - meu mini monitor de atividades no Linux

import platform  # uso pra saber qual é o sistema
import time      # meu "relógio", pra esperar entre uma olhada e outra
import psutil    # a biblioteca que me deixa enxergar CPU, RAM e processos


def system_info():  # aqui eu mostro um resumo do PC
    print("=" * 35)  # repito o "=" 35 vezes pra fazer uma linha
    print("       SENTINEL SECURITY")  # o nome do projeto
    print("=" * 35)  # fecho o cabeçalho
    print(f"Sistema: {platform.system()}")  # qual sistema (o f deixa usar {} no texto)
    print(f"Versão: {platform.release()}")  # versão do kernel
    print(f"CPU: {psutil.cpu_percent(interval=1)}%")  # meço o uso da CPU por 1 segundo
    print(f"RAM: {psutil.virtual_memory().percent}%")  # quanto da memória está em uso


def process_monitor():  # aqui eu vejo quem está gastando mais RAM
    print("\n=== TOP 10 PROCESSOS (RAM) ===")  # título (\n pula uma linha)
    processes = []  # começo com uma lista vazia

    # passo por cada processo, pedindo só o que me interessa
    for process in psutil.process_iter(["pid", "name", "memory_percent"]):
        processes.append(process.info)  # guardo os dados na lista

    # ordeno do que gasta mais pro que gasta menos (se não tiver valor, conta como 0)
    processes.sort(key=lambda p: p["memory_percent"] or 0, reverse=True)

    for p in processes[:10]:  # pego só os 10 primeiros
        ram = p["memory_percent"] or 0  # de novo, evito valor vazio
        print(f"PID: {p['pid']} | Nome: {p['name']} | RAM: {ram:.2f}%")  # .2f = 2 casas


def watch_processes():  # a novidade da v2: avisar quando chega processo novo
    antes = set(psutil.pids())  # tiro a primeira "foto" dos processos
    print("\nVigiando... Ctrl+C para sair.")  # aviso que comecei

    try:  # deixo isso aqui pra conseguir sair sem erro feio
        while True:  # fico rodando pra sempre
            time.sleep(3)  # espero 3 segundos
            depois = set(psutil.pids())  # tiro outra foto

            for pid in depois - antes:  # só quem não estava na foto anterior
                try:  # o processo pode sumir antes de eu olhar
                    nome = psutil.Process(pid).name()  # descubro o nome dele
                    if not nome.startswith("kworker"):  # ignoro os kworker pra não poluir
                        print("Novo processo:", pid, nome)  # mostro o novato
                except psutil.NoSuchProcess:  # se já tinha fechado
                    print("Entrou e já saiu:", pid)  # aviso mesmo assim

            antes = depois  # a foto nova vira a referência da próxima volta
    except KeyboardInterrupt:  # quando eu aperto Ctrl+C
        print("\nVigia encerrado.")  # me despeço


if __name__ == "__main__":  # só roda se eu executar este arquivo direto
    system_info()      # 1º o resumo do PC
    process_monitor()  # 2º o top 10
    watch_processes()  # 3º a vigia (fica por último porque não para sozinha)
