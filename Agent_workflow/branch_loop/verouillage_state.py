# 1. Gestion de l'État et Verrouillage

# Dans un workflow, plusieurs étapes peuvent s'exécuter en parallèle. Pour éviter que deux étapes ne modifient la même donnée en même temps (conditions de concurrence), LlamaIndex utilise un système de verrouillage (locking) via la méthode asynchrone ctx.store.edit_state()

from llama_index.core.workflow import Workflow, step, StartEvent, StopEvent, Context

class CounterWorkflow(Workflow):
    @step
    async def increment(self, ctx: Context, ev: StartEvent) -> StopEvent:
        # Le verrouillage se produit ici avec 'async with'
        async with ctx.store.edit_state() as state:
            current_value = state.get("counter", 0)
            state["counter"] = current_value + 1
            new_val = state["counter"]
            
        return StopEvent(result=f"Valeur du compteur : {new_val}")
    
async def main():
    w = CounterWorkflow(timeout=60, verbose=False)
    result = await w.run()
    print(str(result))

if __name__ == "__main__":
    import asyncio

    asyncio.run(main())