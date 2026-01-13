# Le maintien du contexte entre les exécutions est ce qui transforme un simple script en un système intelligent capable de mémoire. En 2026, avec LlamaIndex Workflows, cela permet de créer des agents qui se souviennent des interactions passées sans avoir à tout recalculer ou tout retransmettre.
# Voici comment maîtriser cette fonctionnalité.
# 1. Le Concept : Session vs Run
# Un Run : Une exécution unique du workflow (un appel à .run()). Par défaut, il crée son propre contexte éphémère.
# Une Session : Plusieurs "Runs" qui partagent le même objet Context. L'état (vos données Pydantic, votre historique) persiste tant que l'objet Context est vivant.

# 2. Exemple Pratique : Agent avec Mémoire de Chat
# Dans cet exemple, l'agent accumule les messages au fur et à mesure des exécutions.

import asyncio
from pydantic import BaseModel, Field
from llama_index.core.workflow import Workflow, step, StartEvent, StopEvent, Context

# 1. État typé pour stocker la mémoire
class ChatState(BaseModel):
    history: list[dict] = Field(default_factory=list)

class ChatWorkflow(Workflow):
    @step
    async def chat(self, ctx: Context[ChatState], ev: StartEvent) -> StopEvent:
        user_msg = getattr(ev, "message", "")
        
        async with ctx.store.edit_state() as state:
            # On ajoute le message à l'historique persistant
            state.history.append({"role": "user", "content": user_msg})
            
            # Simulation d'une réponse (ici on pourrait appeler un LLM)
            response = f"Réponse à : '{user_msg}'. (Total messages: {len(state.history)})"
            state.history.append({"role": "assistant", "content": response})
            
        return StopEvent(result=response)

async def main():
    w = ChatWorkflow()
    # INITIALISATION DU CONTEXTE PERSISTANT (La Mémoire)
    session_context = Context(w)

    # Premier tour de discussion
    print(await w.run(ctx=session_context, message="Bonjour !"))
    
    # Deuxième tour : il se souvient du premier !
    print(await w.run(ctx=session_context, message="Tu vas bien ?"))

asyncio.run(main())
