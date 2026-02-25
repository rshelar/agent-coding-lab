from llm_callers.researcher import run_researcher
from llm_callers.script_writer import run_script_writer
from llm_callers.validator import run_validator
from schemas.validation_result import ValidationResult

MAX_RUNS = 2 # max runs of the pipeline.

def __run_pipeline(topic: str, previous_script: str = None, feedback: str = None) -> (str, ValidationResult):
    # Call researcher LLM to get insights for this topic only first time. We research the topic
    # only once.
    insights = None
    if not previous_script:
        research_result = run_researcher(topic)
        insights = research_result.insights

    # Call script writer LLM to generate a script based on the research insight points.
    script = run_script_writer(points=insights, previous_script=previous_script, feedback=feedback)

    # Call validator to validate the script.
    validation_result = run_validator(script)
    return script, validation_result


def call_agent(topic: str) -> str:
    if not topic:
        raise ValueError("topic not passed to the agent.")

    script = None
    attempt_count = 1
    feedback = None

    while attempt_count <= MAX_RUNS:
        print(f"Attempt: {attempt_count}")
        script, validation_result = __run_pipeline(topic, previous_script=script, feedback=feedback)
        if validation_result.passed:
            return script
        attempt_count += 1
        feedback = validation_result.feedback

    print("Script not generated.")
    return ""

