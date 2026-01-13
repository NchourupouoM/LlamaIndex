from llama_index.core.workflow import Workflow, step
from llama_index.core.workflow.events import Event, StartEvent, StopEvent
from llama_index.llms.google_genai import GoogleGenAI
import random
import os
from dotenv import load_dotenv
load_dotenv()


class LoopEvent(Event):
    num_loops: int


class LoopingWorkflow(Workflow):
    @step
    async def prepare_input(self, ev: StartEvent) -> LoopEvent:
        num_loops = random.randint(0, 10)
        print(f"Will loop {num_loops} times.")
        return LoopEvent(num_loops=num_loops)

    @step
    async def loop_step(self, ev: LoopEvent) -> LoopEvent | StopEvent:
        if ev.num_loops <= 0:
            print("Done looping!")
            return StopEvent(result="Done looping!")
        print(f"Looping... {ev.num_loops} loops remaining.")
        return LoopEvent(num_loops=ev.num_loops-1)
    


async def main():
    w = LoopingWorkflow(timeout=60, verbose=False)
    result = await w.run()
    print(str(result))


if __name__ == "__main__":
    import asyncio

    asyncio.run(main())