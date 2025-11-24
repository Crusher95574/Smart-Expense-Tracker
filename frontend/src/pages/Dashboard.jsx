import React, { useEffect, useState } from "react";
import axios from "axios";
import SimpleLineChart from "../components/SimpleLineChart";

export default function Dashboard(){
  const [forecast, setForecast] = useState(null);
  const [expenses, setExpenses] = useState([]);

  useEffect(()=>{
    async function load(){
      try{
        const f = await axios.get("http://localhost:8000/api/forecasts/latest/1");
        setForecast(f.data.payload);
      }catch(e){
        console.log("No forecast or error", e?.response?.data);
      }
      try{
        const ex = await axios.get("http://localhost:8000/api/expenses/list?user_id=1");
        setExpenses(ex.data);
      }catch(e){}
    }
    load();
  },[]);

  return (
    <div>
      <h2>Forecast</h2>
      {forecast ? (
        <>
          <p><strong>Model:</strong> {forecast.model || 'prophet'} | <strong>Generated:</strong> {forecast.generated_at}</p>
          <SimpleLineChart data={forecast.forecast} />
          <h4>Category totals (inferred)</h4>
          <ul>
            {forecast.category_counts && Object.entries(forecast.category_counts).map(([k,v])=>(
              <li key={k}>{k}: ${parseFloat(v).toFixed(2)}</li>
            ))}
          </ul>
        </>
      ) : <p>No forecast yet. Use the backend `/api/forecasts/generate/1` endpoint.</p>}

      <h2>Recent expenses (sample)</h2>
      <table border="1" cellPadding="6">
        <thead>
          <tr><th>Date</th><th>Amount</th><th>Merchant</th><th>Category</th></tr>
        </thead>
        <tbody>
          {expenses.map(e=>(
            <tr key={e.id}>
              <td>{e.date}</td>
              <td>{e.amount}</td>
              <td>{e.merchant}</td>
              <td>{e.category}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
