import glob
import os


def leia_projektifailid(laiend):
    muster = f"**/*{laiend}"
    failid = glob.glob(muster, recursive=True)
    return failid


def analuusi_faili_sisu(failitee):
    ridade_koguarv = 0
    tuhjad_read = 0
    todo_fixme_kokku = 0

    try:
        with open(failitee, "r", encoding="utf-8") as fail:
            for rida in fail:
                ridade_koguarv += 1

                if rida.strip() == "":
                    tuhjad_read += 1

                todo_fixme_kokku += rida.count("TODO")
                todo_fixme_kokku += rida.count("FIXME")

    except (UnicodeDecodeError, FileNotFoundError):
        return {
            "fail": failitee,
            "viga": "Faili ei saanud lugeda"
        }

    return {
        "fail": failitee,
        "ridade_arv": ridade_koguarv,
        "tuhjad_read": tuhjad_read,
        "todo_fixme": todo_fixme_kokku
    }


def loo_raporti_kataloog(nimi="Analüüsi_Raportid"):
    if not os.path.exists(nimi):
        os.mkdir(nimi)
    return nimi


def leia_failid_algustahega(taht):
    muster = f"{taht}*.*"
    failid = glob.glob(muster)
    return failid


if __name__ == "__main__":
    failid = leia_projektifailid(".py")
    print("Leitud failid:", failid)

    if failid:
        tulemus = analuusi_faili_sisu(failid[0])
        print("Esimese faili analüüs:", tulemus)
