"""Estimativa local de metas de conquistas, sem comunicação com o GitHub."""
import argparse

TARGETS = {"Starstruck": 4096, "Galaxy Brain": 32}


def progress(value: int, target: int) -> tuple[int, float]:
    if value < 0 or target <= 0:
        raise ValueError("contagens precisam ser não negativas e a meta positiva")
    return max(0, target - value), min(100.0, 100 * value / target)


def nonnegative(raw: str) -> int:
    try:
        value = int(raw)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("informe um número inteiro") from exc
    if value < 0:
        raise argparse.ArgumentTypeError("informe um número não negativo")
    return value


def main() -> None:
    parser = argparse.ArgumentParser(description="Estimativa manual: números comunitários, sem garantia do GitHub.")
    parser.add_argument("--stars", type=nonnegative, required=True, help="estrelas em um único repositório")
    parser.add_argument("--answers", type=nonnegative, required=True, help="respostas aceitas em Discussions")
    args = parser.parse_args()
    for name, value in (("Starstruck", args.stars), ("Galaxy Brain", args.answers)):
        remaining, percent = progress(value, TARGETS[name])
        print(f"{name}: {value}/{TARGETS[name]} ({percent:.1f}%), faltam {remaining}")
    print("Estimativa; confirme os requisitos e suas conquistas no GitHub.")


if __name__ == "__main__":
    main()
