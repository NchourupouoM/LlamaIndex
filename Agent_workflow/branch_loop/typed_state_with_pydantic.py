# L'ajout d'un état typé avec Pydantic transforme votre workflow en une application robuste. Au lieu de manipuler un dictionnaire générique (dict), vous manipulez un objet Python dont la structure est validée en temps réel.

from pydantic import BaseModel, Field
from typing import List, Optional
from llama_index.core.workflow import Workflow, step, StartEvent, StopEvent, Context, Event

# --- 1. Définition de l'état typé ---
class BlogPostState(BaseModel):
    title: str = ""
    outline: List[str] = Field(default_factory=list)
    content: Optional[str] = None
    review_count: int = 0

# --- 2. Définition des événements ---
class OutlineEvent(Event):
    suggestions: List[str]

# --- 3. Le Workflow ---
class BlogWorkflow(Workflow):
    
    @step
    async def create_outline(self, ctx: Context[BlogPostState], ev: StartEvent) -> OutlineEvent:
        # Initialisation de l'état typé
        async with ctx.store.edit_state() as state:
            state.title = getattr(ev, "title", "Sujet inconnu")
            state.outline = ["Intro", "Corps", "Conclusion"]
            print(f"✍️ Titre défini : {state.title}")
            
        return OutlineEvent(suggestions=state.outline)

    @step
    async def write_content(self, ctx: Context[BlogPostState], ev: OutlineEvent) -> StopEvent:
        # Accès sécurisé à l'état
        async with ctx.store.edit_state() as state:
            # On utilise les données de l'état pour rédiger
            state.content = f"Article complet basé sur {len(state.outline)} points."
            state.review_count += 1
            
        return StopEvent(result=state.content)

async def main():
    w = BlogWorkflow()

    # 1. On instancie le contexte en passant simplement le workflow 'w'.
    # 2. On NE passe PAS la classe BlogPostState ici.
    #    Le lien avec Pydantic se fait via le typage dans les méthodes @step.
    ctx = Context(w)

    # (Optionnel) Si vous voulez initialiser des valeurs, faites-le via edit_state
    # async with ctx.store.edit_state() as state:
    #     state.title = "Sujet Force"

    # Lancement du workflow
    result = await w.run(ctx=ctx, title="L'IA en 2026")
    print(f"Résultat final : {result}")

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())