const formulario = document.querySelector("#formulario-consulta");
const consulta = document.querySelector("#consulta-input");
const mensaje = document.querySelector("#mensaje");
const boton = document.querySelector("#consultar");
const textoBoton = document.querySelector("#consultar-texto");
const respuesta = document.querySelector("#respuesta");
const categoria = document.querySelector("#respuesta-categoria");
const estado = document.querySelector("#respuesta-estado");
const tituloRespuesta = document.querySelector("#respuesta-titulo");
const textoRespuesta = document.querySelector("#respuesta-texto");
const fuentesContenedor = document.querySelector("#fuentes-contenedor");
const fuentes = document.querySelector("#respuesta-fuentes");

formulario.addEventListener("submit", async (event) => {
  event.preventDefault();
  const texto = consulta.value.trim();

  if (!texto) {
    mensaje.textContent = "Escribe tu consulta para poder ayudarte.";
    consulta.focus();
    return;
  }

  respuesta.hidden = true;
  boton.disabled = true;
  textoBoton.textContent = "Consultando...";
  mensaje.textContent = "Estamos buscando una respuesta en la base de conocimientos.";

  try {
    const response = await fetch("/api/ask", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ question: texto })
    });
    const result = await response.json();

    if (!response.ok) {
      throw new Error(result.error || "No se pudo procesar la consulta.");
    }

    const resolved = result.status === "resolved";
    categoria.textContent = result.category.replaceAll("_", " ");
    estado.textContent = resolved ? "Respondida" : "Requiere revisión";
    tituloRespuesta.textContent = resolved ? "Respuesta" : "Necesita revisión";
    textoRespuesta.textContent = resolved ? result.answer : result.reason;

    fuentes.replaceChildren();
    for (const source of result.sources) {
      const item = document.createElement("li");
      item.textContent = source;
      fuentes.append(item);
    }
    fuentesContenedor.hidden = result.sources.length === 0;
    respuesta.hidden = false;
    mensaje.textContent = "Consulta procesada.";
    consulta.value = "";
  } catch (error) {
    mensaje.textContent = error instanceof Error
      ? error.message
      : "Ocurrió un error al procesar la consulta.";
  } finally {
    boton.disabled = false;
    textoBoton.textContent = "Consultar";
  }
});
