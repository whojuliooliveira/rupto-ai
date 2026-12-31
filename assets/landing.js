const LINK_DO_BOTAO = "https://cal.com/whojuliooliveira/diagnostico";

if (LINK_DO_BOTAO) {
  document.querySelectorAll("[data-agendar]").forEach((botao) => {
    botao.href = LINK_DO_BOTAO;
    botao.removeAttribute("aria-disabled");
  });
}
