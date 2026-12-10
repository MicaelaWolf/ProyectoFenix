const cities = {
  montevideo: {
    name: "Montevideo",
    temperature: 22,
    condition: "Soleado",
    icon: "☀",
  },
  buenosaires: {
    name: "Buenos Aires",
    temperature: 24,
    condition: "Parcialmente nublado",
    icon: "☁",
  },
  madrid: {
    name: "Madrid",
    temperature: 18,
    condition: "Nublado",
    icon: "☁",
  },
  paris: {
    name: "París",
    temperature: 16,
    condition: "Lluvia ligera",
    icon: "☔",
  },
};

const forecastTemplate = [
  { day: "Lun", icon: "☀", high: 24, low: 16 },
  { day: "Mar", icon: "⛅", high: 23, low: 15 },
  { day: "Mié", icon: "☁", high: 21, low: 14 },
  { day: "Jue", icon: "☔", high: 19, low: 13 },
  { day: "Vie", icon: "☀", high: 22, low: 15 },
];

const searchForm = document.querySelector("#search-form");
const cityInput = document.querySelector("#city-search");
const loading = document.querySelector("#loading");
const weatherContent = document.querySelector("#weather-content");
const cityName = document.querySelector("#city-name");
const weatherDate = document.querySelector("#weather-date");
const weatherIcon = document.querySelector("#weather-icon");
const currentTemperature = document.querySelector("#current-temperature");
const weatherCondition = document.querySelector("#weather-condition");
const unitToggle = document.querySelector("#unit-toggle");
const forecast = document.querySelector("#forecast");

let selectedUnit = "C";
let currentData = cities.montevideo;

function toFahrenheit(celsius) {
  return Math.round((celsius * 9) / 5 + 32);
}

function formatTemperature(celsius) {
  const value = selectedUnit === "C" ? celsius : toFahrenheit(celsius);
  return `${value} °${selectedUnit}`;
}

function renderForecast() {
  forecast.innerHTML = forecastTemplate
    .map(
      (item) => `
        <article class="forecast-card">
          <span class="forecast-day">${item.day}</span>
          <span class="forecast-icon" aria-hidden="true">${item.icon}</span>
          <div class="forecast-temperatures">
            <strong>${formatTemperature(item.high)}</strong>
            <span>${formatTemperature(item.low)}</span>
          </div>
        </article>
      `,
    )
    .join("");
}

function renderWeather() {
  cityName.textContent = currentData.name;
  weatherIcon.textContent = currentData.icon;
  weatherIcon.setAttribute("aria-label", currentData.condition);
  weatherCondition.textContent = currentData.condition;
  currentTemperature.textContent = formatTemperature(currentData.temperature);
  renderForecast();
}

function normalizeCity(value) {
  return value
    .toLowerCase()
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .replace(/\s/g, "");
}

searchForm.addEventListener("submit", (event) => {
  event.preventDefault();
  const requestedCity = normalizeCity(cityInput.value);

  if (!requestedCity) {
    cityInput.focus();
    return;
  }

  weatherContent.hidden = true;
  loading.hidden = false;

  window.setTimeout(() => {
    const data = cities[requestedCity] || {
      name: cityInput.value.trim(),
      temperature: 20,
      condition: "Parcialmente soleado",
      icon: "⛅",
    };

    currentData = data;
    renderWeather();
    loading.hidden = true;
    weatherContent.hidden = false;
  }, 450);
});

unitToggle.addEventListener("click", () => {
  selectedUnit = selectedUnit === "C" ? "F" : "C";
  unitToggle.setAttribute(
    "aria-label",
    selectedUnit === "C" ? "Cambiar a Fahrenheit" : "Cambiar a Celsius",
  );
  renderWeather();
});

const today = new Intl.DateTimeFormat("es", {
  weekday: "long",
  day: "numeric",
  month: "long",
}).format(new Date());

weatherDate.textContent = today;
renderWeather();
