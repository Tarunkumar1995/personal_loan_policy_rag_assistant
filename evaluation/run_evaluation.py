
import asyncio
from evaluation.evaluation_dataset import evaluation_data
from evaluation.ragas_evaluation import context_precision,context_recall,answer_relevancy,faithfulness
from tests.run_ingestion import generate_answer
from generation.llm import load_llm
from statistics import mean

llm = load_llm()

async def evaluate_with_retry(metrics,retries =3, **kwargs):

    for attempt in range(retries):
        try:
            return await metrics.ascore(**kwargs)

        except Exception as e:

            if attempt == retries -1 :
                raise RuntimeError(
                    f"Evaluation failed after {retries} attempts: {e}"
                ) from e
            
            await asyncio.sleep(15 * attempt)


async def run_evaluation():

    scores ={
        "context_precision": [],
        "context_recall" : [],
        "faithfulness" : [],
        "answer_relevancy" : []
    }

    for sample in evaluation_data:

        result = generate_answer(
            sample["user_input"], llm=llm
        ) 

        sample["response"] = result["answer"]

        sample["retrieved_contexts"] = result["retrieved_contexts"]

        #Context precision
        cp = await evaluate_with_retry(
            context_precision,
            user_input=sample["user_input"],
            retrieved_contexts=sample["retrieved_contexts"],
            reference=sample["reference"]          
        )

          # Context Recall
        cr = await evaluate_with_retry(
            context_recall,
            user_input=sample["user_input"],
            retrieved_contexts=sample["retrieved_contexts"],
            reference=sample["reference"]
        )
         # Faithfulness
        faith = await evaluate_with_retry(
            faithfulness,
            user_input=sample["user_input"],
            retrieved_contexts=sample["retrieved_contexts"],
            response=sample["response"]
        )

        # Answer Relevancy
        relevancy = await evaluate_with_retry(
            answer_relevancy,
            user_input=sample["user_input"],
            response=sample["response"]
        )


        scores["context_precision"].append(cp.value)
        scores["context_recall"].append(cr.value)
        scores["faithfulness"].append(faith.value)
        scores["answer_relevancy"].append(relevancy.value)


        print("\nQuestion:", sample["user_input"])
        print("Answer:", sample["response"])
        print("Context Precision:", cp.value)
        print("Context Recall:", cr.value)
        print("Faithfulness:", faith.value)
        print("Answer Relevancy:", relevancy.value)

        print("\n===== AVERAGE RAGAS SCORES =====")

        for metric, values in scores.items():
            print(f"{metric}: {mean(values):.4f}")


if __name__ == "__main__":
    asyncio.run(run_evaluation())

