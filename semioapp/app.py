"""Aplicativo principal Streamlit para SemioApp."""

from pathlib import Path

import streamlit as st

APP_TITLE = "SemioApp"
SECTIONS = {
    "Corpus": "Gerencie seus corpus, faça upload e visualize estatísticas básicas.",
    "RS": "Em construção: módulo de Representações Sociais.",
    "Semiótica": "Em construção: módulo de Semiótica Peirceana.",
    "Visualizações": "Em construção: biblioteca de visualizações.",
    "Relatórios": "Em construção: centro de exportações e relatórios.",
}


def load_local_css(path: Path) -> None:
    """Carrega um arquivo CSS local e injeta no app."""
    if path.exists():
        css = path.read_text(encoding="utf-8")
        st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


def render_header() -> None:
    """Renderiza o cabeçalho principal do dashboard."""
    st.markdown(
        """
        <div class="card" style="display:flex; align-items:center; justify-content:space-between;">
            <div>
                <h1 style="margin-bottom:0.2rem;">SemioApp</h1>
                <p style="margin:0; color: var(--muted-text);">
                    Inteligência textual para Representações Sociais e Semiótica Peirceana
                </p>
            </div>
            <div class="metric-icon" aria-hidden="true">📚</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_cards(section: str) -> None:
    """Exibe cards de destaques para cada seção."""
    descriptions = {
        "Corpus": [
            ("Uploads", "Envie arquivos .txt, .csv ou .docx para compor o corpus."),
            ("Pré-processamento", "Configure limpeza, tokenização e dicionários personalizados."),
            ("Histórico", "Acompanhe versões de corpus salvos na base local."),
        ],
        "RS": [
            ("Núcleo", "Identifique elementos centrais via frequência e ordem média."),
            ("Periferia", "Mapeie elementos periféricos e contrastantes."),
            ("Estratégias", "Planeje inferências para relatórios qualitativos."),
        ],
        "Semiótica": [
            ("Ícone", "Classifique representações por similaridade visual."),
            ("Índice", "Detecte marcas contextuais e referenciais."),
            ("Símbolo", "Relacione convenções culturais recorrentes."),
        ],
        "Visualizações": [
            ("Nuvem de Palavras", "Cores suaves e fontes modernas."),
            ("Rede Semântica", "Explore coocorrências e similitude."),
            ("Painel Dinâmico", "Combine gráficos interativos em tabs."),
        ],
        "Relatórios": [
            ("PDF & DOCX", "Exporte narrativas analíticas completas."),
            ("CSV", "Baixe tabelas e métricas consolidadas."),
            ("PNG", "Salve gráficos em alta resolução."),
        ],
    }

    cols = st.columns(3, gap="large")
    for col, (title, description) in zip(cols, descriptions.get(section, [])):
        with col:
            st.markdown(
                f"""
                <div class="metric-card">
                    <div class="metric-icon">✨</div>
                    <div>
                        <div class="metric-value">{title}</div>
                        <div class="metric-label">{description}</div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )


def render_section(section: str) -> None:
    """Renderiza o conteúdo principal para a seção selecionada."""
    st.markdown(
        f"""
        <div class="card">
            <h2 style=\"margin-bottom:0.5rem;\">{section}</h2>
            <p style=\"margin-bottom:1.5rem; color: var(--muted-text);\">{SECTIONS.get(section, '')}</p>
            <div style=\"padding:1rem; border: 1px dashed var(--secondary-color); border-radius: var(--radius); background:#FFF; text-align:center; color: var(--muted-text);\">
                🚧 Em construção: recursos detalhados desta seção estarão disponíveis em breve.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    render_cards(section)


def sidebar_navigation() -> str:
    """Controla a navegação pelo menu lateral."""
    st.sidebar.image("https://placehold.co/200x80?text=SemioApp", use_column_width=True)
    st.sidebar.markdown("---")
    st.sidebar.subheader("Navegação")
    section = st.sidebar.radio("Escolha uma seção", list(SECTIONS.keys()))
    st.sidebar.markdown("---")
    st.sidebar.subheader("Status")
    st.sidebar.info(
        "Protótipo inicial com estrutura pronta para integrações futuras."
    )
    return section


def main() -> None:
    """Função principal do aplicativo."""
    st.set_page_config(
        page_title=APP_TITLE,
        layout="wide",
        page_icon="📊",
        initial_sidebar_state="expanded",
    )

    load_local_css(Path("semioapp/assets/styles.css"))

    selected_section = sidebar_navigation()
    render_header()
    render_section(selected_section)


if __name__ == "__main__":
    main()
