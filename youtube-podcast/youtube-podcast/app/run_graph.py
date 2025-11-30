import argparse
from .graph_pipeline import build_graph, PipelineState

def main():
    parser = argparse.ArgumentParser(description="Run the YouTube Podcast LangGraph pipeline")
    parser.add_argument("--topic", type=str, default=None, help="Podcast topic (if omitted, you'll be prompted)")
    args = parser.parse_args()

    graph = build_graph()

    initial_state: PipelineState = {}
    if args.topic:
        initial_state["topic"] = args.topic

    final_state = graph.invoke(initial_state)

    video_url = final_state.get("video_url")
    if video_url:
        print("\n✅ Podcast video successfully created and uploaded to YouTube!")
        print("YouTube Link:", video_url)
    else:
        print("\n❌ Upload failed.")
        if "error" in final_state:
            print("Reason:", final_state["error"]) 

if __name__ == "__main__":
    main()
