
import React, { useState } from "react";
import { Line } from "react-chartjs-2";

function App() {
  const [data, setData] = useState(null);
  const [signal, setSignal] = useState(null);

  const fetchChart = async () => {
    const res = await fetch("http://127.0.0.1:8000/chart");
    const json = await res.json();

    setData({
      labels: json.dates,
      datasets: [{ label: "Price", data: json.prices }]
    });
  };

  const fetchSignal = async () => {
    const res = await fetch("http://127.0.0.1:8000/analyze");
    const json = await res.json();
    setSignal(json);
  };

  return (
    <div style={{padding:20}}>
      <h1>StockSense AI PRO</h1>

      <button onClick={fetchSignal}>Get Signal</button>
      {signal && (
        <div>
          <p>{signal.stock}</p>
          <p>{signal.signal}</p>
          <p>{signal.price}</p>
        </div>
      )}

      <button onClick={fetchChart}>Load Chart</button>
      {data && <Line data={data} />}

      <h3>Upload Portfolio (Demo)</h3>
      <input type="file" />
    </div>
  );
}

export default App;
