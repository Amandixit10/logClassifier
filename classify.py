
from processors.regex_processor import classify_with_regex
from processors.bert_processor import classify_with_bert
from processors.llm_processor import classify_with_llm

def hybrid_classify(message: str) -> str:
    label = classify_with_regex(message)
    if label:
        return label
    try:
        return classify_with_bert(message)
    except:
        return classify_with_llm(message)
