from app.fetcher.arxiv import fetch_arxiv_papers
from app.core.config import load_config
from app.scorer.filter import filter_papers
from app.scorer.llm_ranker import rank_with_llm
from app.scorer.parser import parse_llm_output
from app.recommender.standby import get_time_slots, get_current_slot, update_standby


def main():
    config = load_config()
    topics = config["topics"]

    print("\n🚀 Arxee starting research cycle...\n")

    # Step 1: Fetch
    papers = fetch_arxiv_papers(topics, max_results=50)
    print(f"📥 Fetched {len(papers)} papers\n")

    # Step 2: Filter
    filtered_papers = filter_papers(papers)
    print(f"🧹 Filtered to {len(filtered_papers)} relevant papers\n")

    print("🤖 Arxee is thinking...\n")

    # Step 3: LLM ranking
    llm_output = rank_with_llm(filtered_papers)

    # Step 4: Parse
    parsed_papers = parse_llm_output(llm_output, filtered_papers)

    if not parsed_papers:
        print("⚠️ No papers parsed.")
        return

    # 🧠 Step 5: Standby logic
    slots = get_time_slots(config)
    current_slot = get_current_slot(slots)

    best_for_slot = update_standby(current_slot, parsed_papers)

    print("\n🧠 Standby System:\n")
    print(f"Current Slot: {current_slot}:00")

    print("\n🔥 Best Paper for this slot:\n")
    print(f"📄 {best_for_slot['title']}")
    print(f"💡 {best_for_slot['reason']}")
    print(f"🔗 {best_for_slot['link']}")
    print("-" * 60)


if __name__ == "__main__":
    main()