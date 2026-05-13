from __future__ import annotations
import requests


def ask_local_ai(prompt: str, system: str = "You are a helpful local assistant.") -> dict:
    try:
        full_prompt = f"{system}\n\n{prompt}"
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={"model": "llama3.1", "prompt": full_prompt, "stream": False},
            timeout=8,
        )
        if response.ok:
            return {"mode": "ollama", "text": response.json().get("response", "").strip()}
    except Exception:
        pass
    return {"mode": "fallback", "text": fallback_answer(prompt)}


def fallback_answer(prompt: str) -> str:
    lower = prompt.lower()
    if "risk" in lower or "risco" in lower:
        return "Fallback local: prioriza itens com maior impacto, menor esforço e risco operacional visível."
    if "summary" in lower or "resumo" in lower:
        return "Fallback local: cria um resumo em três partes: contexto, sinais principais e próxima ação."
    return "Fallback local: sem LLM ativo. Usa regras locais, métricas e recomendações determinísticas."
