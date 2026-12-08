
class ObservationEngine:

    def observe(self, execution_result):

        if not isinstance(execution_result, dict):
            return {
                "status": "FAILED",
                "observation": "Invalid execution response"
            }

        execution_status = execution_result.get("status")
        result = execution_result.get("result")

        if execution_status == "SUCCESS":

            return {
                "status": "SUCCESS",
                "observation": "Tool executed successfully",
                "result": result,
                "next_action": "RETURN_RESULT"
            }

        return {
            "status": "FAILED",
            "observation": "Tool execution failed",
            "result": result,
            "next_action": "REPORT_FAILURE"
        }


if __name__ == "__main__":

    observer = ObservationEngine()

    sample_result = {
        "status": "FAILED",
        "tool": "calculator",
        "result": 100
    }

    observation = observer.observe(sample_result)

    print("\n===== AEGIS OBSERVATION ENGINE =====")
    print(observation)
