const formulario = document.querySelector("#formulario-consulta");
const consulta = document.querySelector("#consulta-input");
const mensaje = document.querySelector("#mensaje");

formulario.addEventListener("submit", (event) => {
  event.preventDefault();
  const texto = consulta.value.trim();

  if (!texto) {
    mensaje.textContent = "Escribe tu consulta para poder ayudarte.";
    consulta.focus();
    return;
  }

  mensaje.textContent = `Demo: tu consulta “${texto}” se mostró en esta página.`;
  consulta.value = "";
});
