from __future__ import annotations

from pathlib import Path
import sys
import json

import streamlit as st

# Allow dashboard to import app modules when run from project root.
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from app.rag_service import RAGService


st.set_page_config(
    page_title="5G RAN Knowledge Copilot",
    page_icon="📡",
    layout="wide",
)

EXAMPLE_QUESTIONS = [
    "High DL PRB utilization, high active UE count, acceptable SINR, and low throughput. What is the likely issue?",
    "Why is PUCCH utilization high during busy hour?",
    "Poor SINR, high BLER, low MCS, and low throughput. What should I check?",
    "Should I immediately publish an A1 policy if only DL throughput is low?",
    "What does a too-late handover pattern look like?",
    "RACH completion success is low and PUSCH SINR is poor. What is the likely root cause?",
    "How do I distinguish a capacity-bound cell from an RF-quality limited cell?",
]


@st.cache_resource
def get_service() -> RAGService:
    return RAGService(ROOT)


@st.cache_data
def get_sources() -> list[dict]:
    return get_service().list_sources()


def run_query(question: str, top_k: int, backend: str) -> dict:
    service = get_service()
    return service.ask(question=question, top_k=top_k, backend=backend)


def citation_table(citations: list[dict]) -> list[dict]:
    return [
        {
            "Citation": c.get("citation_id"),
            "Source": c.get("source_path"),
            "Heading": c.get("heading"),
            "Type": c.get("source_type"),
            "Score": c.get("score"),
        }
        for c in citations
    ]


def main() -> None:
    st.title("📡 5G RAN Knowledge Copilot")
    st.caption(
        "RAG-powered telecom engineering assistant with source-grounded answers, "
        "citations, missing KPI suggestions, and guardrails."
    )

    with st.sidebar:
        st.header("Settings")

        backend = st.selectbox(
            "Retrieval backend",
            options=["local", "chroma"],
            index=0,
            help="Use local by default. Chroma requires chromadb and a built index.",
        )

        top_k = st.slider(
            "Retrieved chunks",
            min_value=3,
            max_value=12,
            value=6,
            step=1,
        )

        st.divider()

        st.header("Knowledge Base")
        sources = get_sources()
        st.metric("Sources", len(sources))

        source_types = {}
        for source in sources:
            source_types[source["source_type"]] = source_types.get(source["source_type"], 0) + 1

        for source_type, count in sorted(source_types.items()):
            st.write(f"**{source_type}**: {count}")

        st.divider()

        with st.expander("Example questions", expanded=False):
            for q in EXAMPLE_QUESTIONS:
                if st.button(q, key=f"example_{q}", use_container_width=True):
                    st.session_state["question"] = q

    col_main, col_side = st.columns([2.2, 1])

    with col_main:
        st.subheader("Ask a telecom engineering question")

        default_question = st.session_state.get("question", EXAMPLE_QUESTIONS[0])

        question = st.text_area(
            "Question",
            value=default_question,
            height=110,
            help="Ask about KPIs, RCA patterns, PUCCH, RACH, mobility, capacity, RF, or O-RAN guardrails.",
        )

        ask_clicked = st.button("Ask Copilot", type="primary", use_container_width=True)

        if ask_clicked:
            if not question.strip():
                st.warning("Enter a question first.")
            else:
                with st.spinner("Retrieving telecom knowledge and generating grounded answer..."):
                    try:
                        response = run_query(question.strip(), top_k=top_k, backend=backend)
                        st.session_state["last_response"] = response
                    except Exception as exc:
                        st.error(f"Query failed: {exc}")

        response = st.session_state.get("last_response")

        if response:
            st.divider()
            st.subheader("Grounded Answer")
            st.markdown(response["answer"])

            metric_cols = st.columns(3)
            metric_cols[0].metric("Likely Issue", response.get("likely_issue", "unknown").replace("_", " "))
            metric_cols[1].metric("Confidence", response.get("confidence", "unknown"))
            metric_cols[2].metric("Citations", len(response.get("citations", [])))

            missing_kpis = response.get("missing_kpis", [])
            if missing_kpis:
                st.warning("Missing or useful KPIs to confirm diagnosis:")
                st.write(", ".join(missing_kpis))

            st.subheader("Citations")
            st.dataframe(citation_table(response.get("citations", [])), use_container_width=True, hide_index=True)

            st.subheader("Retrieved Context")
            for i, item in enumerate(response.get("retrieved_context", []), start=1):
                label = (
                    f"{i}. {item.get('source_path')} → {item.get('heading')} "
                    f"(score={item.get('score')})"
                )
                with st.expander(label, expanded=(i <= 2)):
                    meta_cols = st.columns(4)
                    meta_cols[0].write(f"**Type:** {item.get('source_type')}")
                    meta_cols[1].write(f"**Domain:** {item.get('domain')}")
                    meta_cols[2].write(f"**Scenario:** {item.get('scenario')}")
                    meta_cols[3].write(f"**Issue:** {item.get('issue_type')}")
                    st.write(item.get("text", ""))

            with st.expander("Raw JSON response", expanded=False):
                st.json(response)

    with col_side:
        st.subheader("What this demonstrates")

        st.markdown(
            """
            This dashboard demonstrates:

            - Markdown knowledge-base ingestion
            - Chunk-based retrieval
            - Local vector search
            - Optional ChromaDB search
            - Source-grounded answer generation
            - Citation traceability
            - Missing KPI suggestions
            - Guardrail reminders
            """
        )


        st.divider()
        st.header("Eval Summary")
        eval_summary_path = ROOT / "artifacts" / "evals" / "rag_eval_summary.json"
        if eval_summary_path.exists():
            try:
                eval_summary = json.loads(eval_summary_path.read_text(encoding="utf-8"))
                st.metric("Avg Score", eval_summary.get("avg_overall_score", "n/a"))
                st.metric("Pass Rate", eval_summary.get("pass_rate", "n/a"))
            except Exception:
                st.caption("Eval summary could not be loaded.")
        else:
            st.caption("Run `python scripts/run_rag_evals.py` to generate eval metrics.")

        st.subheader("Source Browser")

        source_filter = st.selectbox(
            "Source type",
            options=["all"] + sorted({s["source_type"] for s in sources}),
        )

        filtered_sources = [
            s for s in sources
            if source_filter == "all" or s["source_type"] == source_filter
        ]

        for source in filtered_sources:
            with st.expander(source["source_path"]):
                st.write(f"**Title:** {source.get('title')}")
                st.write(f"**Domain:** {source.get('domain')}")
                if source.get("scenario"):
                    st.write(f"**Scenario:** {source.get('scenario')}")
                if source.get("issue_type"):
                    st.write(f"**Issue type:** {source.get('issue_type')}")


if __name__ == "__main__":
    main()
