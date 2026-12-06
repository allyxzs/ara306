from __future__ import annotations
from math import comb, factorial, exp, fsum, lgamma, log

class ModelError(ValueError):
    pass


def _int(value, label, maximum=10_000):
    if isinstance(value, bool) or not isinstance(value, int):
        raise ModelError(f"{label}: informe um número inteiro.")
    if value < 0 or value > maximum:
        raise ModelError(f"{label}: use um inteiro entre 0 e {maximum}.")
    return value


def _binomial_pmf(n: int, p: float, k: int) -> float:
    if p == 0:
        return 1.0 if k == 0 else 0.0
    if p == 1:
        return 1.0 if k == n else 0.0
    log_value = (lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1)
                 + k * log(p) + (n - k) * log1p(-p))
    return exp(log_value)


def log1p(value: float) -> float:
    # Kept local to make the numerically stable expression explicit.
    from math import log1p as _log1p
    return _log1p(value)


def solve(payload: dict) -> dict:
    operation = payload.get("operation")
    if operation not in {"permutation", "variation", "combination", "binomial"}:
        raise ModelError("Escolha uma operação combinatória válida.")
    n = _int(payload.get("n"), "N")

    if operation == "permutation":
        if n > 1500:
            raise ModelError("Para preservar uma resposta legível, use N até 1.500.")
        value = factorial(n)
        return {"operation": operation, "status": "ok", "value": str(value), "formula": "P(n) = n!",
                "steps": [f"Organizamos {n} elemento(s) distintos.", f"Há {n} escolhas para a primeira posição, {max(n-1,0)} para a seguinte, e assim por diante.", f"Multiplicamos as escolhas: {n}! = {value:,}."]}

    k = _int(payload.get("k"), "K")
    if operation == "variation":
        repetition = bool(payload.get("repetition", False))
        if not repetition and k > n:
            raise ModelError("Sem repetição, K não pode ser maior que N.")
        value = n**k if repetition else factorial(n)//factorial(n-k)
        formula = "Aᵣ(n,k) = nᵏ" if repetition else "A(n,k) = n! / (n−k)!"
        steps = [f"Selecionamos {k} posição(ões) entre {n} elemento(s).", "A ordem importa; por isso, trocar a posição dos elementos cria outro arranjo.", f"{('Com repetição' if repetition else 'Sem repetição')}: {formula} = {value:,} possibilidade(s)."]
    elif operation == "combination":
        repetition = bool(payload.get("repetition", False))
        if repetition:
            if n == 0:
                raise ModelError("Com repetição, informe pelo menos uma categoria (N ≥ 1).")
            value = comb(n+k-1, k)
            formula = "Cᵣ(n,k) = (n+k−1)! / [k!(n−1)!]"
            detail = f"Aplicamos a fórmula de combinações com repetição usando n+k−1 = {n+k-1}."
        else:
            if k > n:
                raise ModelError("Sem repetição, K não pode ser maior que N.")
            value = comb(n, k)
            formula = "C(n,k) = n! / [k!(n−k)!]"
            detail = "A ordem não importa; grupos com os mesmos elementos contam uma única vez."
        steps = [f"Escolhemos {k} elemento(s) entre {n} opção(ões).", detail, f"{formula} = {value:,} grupo(s) possível(is)."]
    else:
        if n > 10_000:
            raise ModelError("Para calcular a distribuição binomial, use N até 10.000.")
        p = payload.get("p")
        if isinstance(p, bool) or not isinstance(p, (int, float)) or not 0 <= p <= 1:
            raise ModelError("Informe uma probabilidade p entre 0 e 1.")
        if k > n:
            raise ModelError("K não pode ser maior que N.")
        p = float(p)
        exact = _binomial_pmf(n, p, k)
        at_most = fsum(_binomial_pmf(n, p, i) for i in range(k+1))
        distribution = [_binomial_pmf(n, p, i) for i in range(n+1)] if n <= 120 else []
        return {"operation": operation, "status": "ok", "formula": "P(X=k) = C(n,k) · pᵏ · (1−p)ⁿ⁻ᵏ",
                "probability": exact, "atMost": min(at_most, 1.0), "mean": n*p,
                "standardDeviation": (n*p*(1-p))**0.5, "distribution": distribution,
                "steps": [f"Modelamos {n} tentativa(s) independentes, cada uma com chance p = {p:g}.", f"Exatamente {k} sucesso(s): C({n},{k}) · {p:g}^{k} · (1−{p:g})^{n-k}.", f"A chance acumulada de até {k} sucesso(s) é {min(at_most,1.0):.8%}."]}

    return {"operation": operation, "status": "ok", "value": str(value), "formula": formula, "steps": steps}
