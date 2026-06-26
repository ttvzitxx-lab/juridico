import streamlit as st
import pandas as pd
import io
from datetime import datetime
import contracts_backend as cb

st.set_page_config(
    page_title="Jurídico — Gestão de Contratos",
    page_icon="⚖️",
    layout="wide",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@300;400;500;600;700&display=swap');
html, body, [class*="css"] { font-family: 'IBM Plex Sans', sans-serif; }

section[data-testid="stSidebar"] {
    background: #1a1f3c !important;
    border-right: 3px solid #c8a96e !important;
}
section[data-testid="stSidebar"] * { color: #fff !important; }
section[data-testid="stSidebar"] button {
    background: rgba(255,255,255,0.05) !important;
    border: 1px solid rgba(255,255,255,0.12) !important;
    color: #e8e4dc !important;
    border-radius: 4px !important;
    font-size: 0.82rem !important;
    font-weight: 500 !important;
    margin-bottom: 3px !important;
    text-align: left !important;
}
section[data-testid="stSidebar"] button:hover {
    background: rgba(200,169,110,0.2) !important;
    border-color: #c8a96e !important;
    color: #c8a96e !important;
}

.top-bar {
    background: #1a1f3c;
    padding: 0.4rem 1.5rem;
    display: flex;
    align-items: center;
    justify-content: space-between;
}
.top-bar span { font-size: 0.72rem; color: #9ba3c7; letter-spacing: 0.03em; }
.top-bar .badge {
    background: #c8a96e; color: #1a1f3c;
    font-size: 0.68rem; font-weight: 700;
    padding: 2px 10px; border-radius: 3px; letter-spacing: 0.06em;
}

.inst-header {
    background: #fff;
    border-bottom: 4px solid #c8a96e;
    padding: 1rem 1.5rem;
    display: flex; align-items: center; gap: 1rem;
}
.inst-logo {
    width: 52px; height: 52px; background: #1a1f3c;
    border-radius: 6px; display: flex; align-items: center;
    justify-content: center; font-size: 1.6rem; flex-shrink: 0;
}
.inst-name { font-size: 1.25rem; font-weight: 700; color: #1a1f3c; }
.inst-sub { font-size: 0.72rem; color: #666; text-transform: uppercase; letter-spacing: 0.08em; }
.inst-right { margin-left: auto; text-align: right; }
.inst-right .date { font-size: 0.72rem; color: #888; }

.breadcrumb {
    font-size: 0.74rem; color: #888;
    margin-bottom: 1.25rem; padding: 0.5rem 0;
    border-bottom: 1px solid #eee;
}
.breadcrumb span { color: #1a1f3c; font-weight: 500; }

.sec-title {
    display: flex; align-items: center; gap: 10px;
    margin-bottom: 1rem; padding-bottom: 0.6rem;
    border-bottom: 2px solid #1a1f3c;
}
.sec-title h3 {
    font-size: 0.92rem; font-weight: 700; color: #1a1f3c;
    text-transform: uppercase; letter-spacing: 0.08em; margin: 0;
}
.sec-title .tag {
    background: #c8a96e; color: #1a1f3c;
    font-size: 0.65rem; font-weight: 700;
    padding: 2px 8px; border-radius: 2px; letter-spacing: 0.06em;
}
</style>
""", unsafe_allow_html=True)

hoje = datetime.now().strftime("%d/%m/%Y — %H:%M")

with st.sidebar:
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("### ⚖️ JURÍDICO")
    st.markdown("Gestão de Contratos")
    st.markdown("---")
    if st.button("📋  Dashboard", use_container_width=True):
        st.session_state.pagina = "dashboard"
        st.rerun()
    if st.button("📄  Contratos", use_container_width=True):
        st.session_state.pagina = "contratos"
        st.rerun()
    if st.button("➕  Novo Contrato", use_container_width=True):
        st.session_state.pagina = "novo"
        st.rerun()

if "pagina" not in st.session_state:
    st.session_state.pagina = "contratos"

# ── Cabeçalho comum ──────────────────────────────────────────────────────────
st.markdown(f"""
<div class="top-bar">
  <span>⚖️ Sistema Jurídico · Gestão de Contratos</span>
  <span class="badge">INTERNO</span>
</div>
<div class="inst-header">
  <div class="inst-logo">⚖️</div>
  <div>
    <div class="inst-name">Jurídico</div>
    <div class="inst-sub">Gestão e acompanhamento de contratos</div>
  </div>
  <div class="inst-right"><div class="date">{hoje}</div></div>
</div>
""", unsafe_allow_html=True)

stats = cb.stats()

# ════════════════════════════════════════════════════════════════════════════
# DASHBOARD
# ════════════════════════════════════════════════════════════════════════════
if st.session_state.pagina == "dashboard":
    st.markdown('<div class="breadcrumb">Início › <span>Dashboard</span></div>', unsafe_allow_html=True)

    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("📋 Total", stats["total"])
    c2.metric("⏳ Pendentes", stats["pendentes"],
              delta=f"🔴 {stats['pendentes_alta_prioridade']} urgentes" if stats["pendentes_alta_prioridade"] else None,
              delta_color="inverse")
    c3.metric("🔍 Em Revisão", stats["em_revisao"])
    c4.metric("✅ Lidos", stats["lidos"])
    c5.metric("🗄️ Arquivados", stats["arquivados"])

    if stats["pendentes_alta_prioridade"]:
        st.error(f"🔴 **{stats['pendentes_alta_prioridade']} contrato(s) com prioridade ALTA** aguardando leitura!")

    st.markdown("---")

    df_todos = cb.listar_todos()
    if not df_todos.empty:
        col_g1, col_g2 = st.columns(2)
        with col_g1:
            st.markdown("**Contratos por Status**")
            st.bar_chart(df_todos["Status"].value_counts())
        with col_g2:
            st.markdown("**Contratos por Tipo**")
            st.bar_chart(df_todos["Tipo"].value_counts())

        st.markdown("---")
        st.markdown('<div class="sec-title"><h3>Últimos adicionados</h3></div>', unsafe_allow_html=True)
        st.dataframe(
            df_todos[["ID","Nome","Tipo","Status","Prioridade","Adicionado_em"]].tail(10).iloc[::-1],
            use_container_width=True, hide_index=True
        )
    else:
        st.info("Nenhum contrato cadastrado ainda. Use **➕ Novo Contrato** para começar.")

# ════════════════════════════════════════════════════════════════════════════
# CONTRATOS (abas por status)
# ════════════════════════════════════════════════════════════════════════════
elif st.session_state.pagina == "contratos":
    st.markdown('<div class="breadcrumb">Início › <span>Contratos</span></div>', unsafe_allow_html=True)

    aba_pend, aba_rev, aba_lidos, aba_arq, aba_todos = st.tabs([
        f"⏳ Pendentes ({stats['pendentes']})",
        f"🔍 Em Revisão ({stats['em_revisao']})",
        f"✅ Lidos ({stats['lidos']})",
        f"🗄️ Arquivados ({stats['arquivados']})",
        f"📋 Todos ({stats['total']})",
    ])

    def _painel(df_aba: pd.DataFrame, key_prefix: str, mostrar_lido=False):
        if df_aba.empty:
            st.info("Nenhum contrato nesta categoria.")
            return

        col_f1, col_f2, col_f3 = st.columns(3)
        with col_f1:
            tipos = ["Todos"] + sorted(df_aba["Tipo"].dropna().unique().tolist())
            ft = st.selectbox("Tipo", tipos, key=f"{key_prefix}_tipo")
        with col_f2:
            prios = ["Todas"] + sorted(df_aba["Prioridade"].dropna().unique().tolist())
            fp = st.selectbox("Prioridade", prios, key=f"{key_prefix}_prio")
        with col_f3:
            busca = st.text_input("Buscar", key=f"{key_prefix}_busca")

        df_f = df_aba.copy()
        if ft != "Todos":
            df_f = df_f[df_f["Tipo"] == ft]
        if fp != "Todas":
            df_f = df_f[df_f["Prioridade"] == fp]
        if busca:
            mask = (df_f["Nome"].str.contains(busca, case=False, na=False) |
                    df_f["Parte_A"].str.contains(busca, case=False, na=False) |
                    df_f["Parte_B"].str.contains(busca, case=False, na=False))
            df_f = df_f[mask]

        st.caption(f"{len(df_f)} contrato(s) exibido(s)")

        for _, row in df_f.iterrows():
            cid = int(row["ID"])
            prio_icon = {"Alta": "🔴", "Média": "🟡", "Baixa": "🟢"}.get(str(row.get("Prioridade", "")), "")
            with st.expander(f"{prio_icon} **#{cid:04d}** — {row['Nome']}  `{row['Tipo']}`"):
                col_i, col_a = st.columns([2, 1])
                with col_i:
                    st.markdown(f"**Parte A:** {row.get('Parte_A','—')}")
                    st.markdown(f"**Parte B:** {row.get('Parte_B','—')}")
                    st.markdown(f"**Descrição:** {row.get('Descricao','—')}")
                    if str(row.get("Tags","")).strip():
                        st.markdown(f"**Tags:** `{row['Tags']}`")
                    if str(row.get("Lido_em","")).strip():
                        st.markdown(f"**Lido em:** {row['Lido_em']} · **por:** {row.get('Lido_por','—')}")
                    nova_obs = st.text_area("Observações", value=str(row.get("Observacoes","")),
                                            key=f"obs_{key_prefix}_{cid}", height=80)
                    if st.button("💾 Salvar observação", key=f"salv_{key_prefix}_{cid}"):
                        cb.atualizar_observacoes(cid, nova_obs)
                        st.success("Salvo!")
                        st.rerun()

                with col_a:
                    st.markdown(f"**Adicionado:** {row.get('Adicionado_em','—')}")
                    st.markdown(f"**Prioridade:** {prio_icon} {row.get('Prioridade','—')}")
                    arq_bytes, arq_nome = cb.obter_arquivo(cid)
                    if arq_bytes:
                        st.download_button("⬇️ Baixar arquivo", arq_bytes, arq_nome,
                                           key=f"dl_{key_prefix}_{cid}")

                    novo_st = st.selectbox("Status", cb.STATUS_OPTIONS,
                                           index=cb.STATUS_OPTIONS.index(row["Status"]) if row["Status"] in cb.STATUS_OPTIONS else 0,
                                           key=f"st_{key_prefix}_{cid}")

                    if mostrar_lido and novo_st == "Lido":
                        lido_por = st.text_input("Lido por", key=f"lp_{key_prefix}_{cid}")
                        if st.button("✅ Confirmar Leitura", key=f"mlido_{key_prefix}_{cid}"):
                            if not lido_por.strip():
                                st.warning("Informe quem leu.")
                            else:
                                cb.marcar_como_lido(cid, lido_por)
                                st.success("Marcado como lido!")
                                st.rerun()
                    else:
                        if st.button("💾 Atualizar Status", key=f"upst_{key_prefix}_{cid}"):
                            cb.atualizar_status(cid, novo_st)
                            st.success(f"Status → {novo_st}")
                            st.rerun()

                    st.markdown("---")
                    if st.button("🗑️ Excluir", key=f"del_{key_prefix}_{cid}", type="secondary"):
                        cb.excluir_contrato(cid)
                        st.warning("Excluído.")
                        st.rerun()

    with aba_pend:
        st.markdown("### Contratos aguardando leitura")
        _painel(cb.listar_por_status("Pendente"), "pend", mostrar_lido=True)

    with aba_rev:
        st.markdown("### Contratos em revisão")
        _painel(cb.listar_por_status("Em Revisão"), "rev", mostrar_lido=True)

    with aba_lidos:
        st.markdown("### Contratos já lidos")
        _painel(cb.listar_por_status("Lido"), "lidos")

    with aba_arq:
        st.markdown("### Contratos arquivados")
        _painel(cb.listar_por_status("Arquivado"), "arq")

    with aba_todos:
        st.markdown("### Todos os contratos")
        df_todos = cb.listar_todos()
        if not df_todos.empty:
            st.dataframe(
                df_todos[["ID","Nome","Tipo","Parte_A","Parte_B","Status","Prioridade","Adicionado_em","Lido_em","Lido_por"]],
                use_container_width=True, hide_index=True
            )
            buf = io.BytesIO()
            df_todos.to_excel(buf, index=False)
            st.download_button("⬇️ Exportar todos (.xlsx)", buf.getvalue(), "contratos.xlsx",
                               "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                               use_container_width=True)
        else:
            st.info("Nenhum contrato cadastrado.")

# ════════════════════════════════════════════════════════════════════════════
# NOVO CONTRATO
# ════════════════════════════════════════════════════════════════════════════
elif st.session_state.pagina == "novo":
    st.markdown('<div class="breadcrumb">Início › Contratos › <span>Novo Contrato</span></div>', unsafe_allow_html=True)
    st.markdown('<div class="sec-title"><h3>Cadastrar novo contrato</h3><span class="tag">CAMPOS * OBRIGATÓRIOS</span></div>', unsafe_allow_html=True)

    with st.form("form_novo_contrato", clear_on_submit=True):
        col1, col2 = st.columns(2)
        with col1:
            nome_c = st.text_input("Nome / título do contrato *", placeholder="Ex.: Contrato de prestação de serviços")
            tipo_c = st.selectbox("Tipo *", cb.TIPO_OPTIONS)
            parte_a = st.text_input("Parte A (contratante) *")
        with col2:
            prioridade_c = st.selectbox("Prioridade *", cb.PRIORIDADE_OPTIONS)
            tags_c = st.text_input("Tags (separadas por vírgula)", placeholder="vigente, urgente, renovação")
            parte_b = st.text_input("Parte B (contratado) *")

        descricao_c = st.text_area("Descrição / resumo do objeto contratual", height=100)
        arquivo_up = st.file_uploader("Arquivo do contrato", type=["pdf","docx","doc","txt","png","jpg"])

        if st.form_submit_button("➕ CADASTRAR CONTRATO", use_container_width=True):
            if not nome_c or not parte_a or not parte_b:
                st.error("⚠️ Preencha: Nome, Parte A e Parte B.")
            else:
                arq_bytes = arquivo_up.read() if arquivo_up else None
                arq_nome = arquivo_up.name if arquivo_up else None
                novo_id = cb.adicionar_contrato(
                    nome=nome_c, tipo=tipo_c, parte_a=parte_a, parte_b=parte_b,
                    descricao=descricao_c, prioridade=prioridade_c, tags=tags_c,
                    arquivo_bytes=arq_bytes, arquivo_nome=arq_nome
                )
                st.success(f"✅ Contrato **#{novo_id:04d}** cadastrado! Disponível na aba **Pendentes**.")
                st.balloons()
