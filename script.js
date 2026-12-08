const consulta = document.querySelector("#consulta");
const boton = document.querySelector("#consultar");
const mensaje = document.querySelector("#mensaje");

boton.addEventListener("click", () => {
  const texto = consulta.value.trim();
  mensaje.textContent = texto
    ? `Consulta ingresada: ${texto}`
    : "Ingresa una consulta.";
});
